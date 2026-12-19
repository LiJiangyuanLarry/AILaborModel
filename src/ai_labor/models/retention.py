"""Discounted losses from deferring staff adjustments in the benchmark firm."""

from collections.abc import Iterator
from functools import lru_cache
from itertools import pairwise
from math import erfc, exp, inf, isfinite, log, log1p, sqrt

from ai_labor.numerics import simpson_weights
from ai_labor.parameters import BASE, BENCHMARK

from .adjustment import hours_band
from .technology import Technology

RATE, HIRE = BENCHMARK.rate, BENCHMARK.hiring
DISCOUNT = RATE + BASE.attrition
VAR = BASE.volatility**2
DRIFT = BASE.attrition - VAR / 2
type Interval = tuple[float, float]


def retention_costs(q: float, years: float, panels: int = 256) -> tuple[float, float]:
    """PV losses from waiting and from keeping headcount fixed, for X = N = 1.

    Values are fractions of initial annual labor cost. Waiting permits natural
    attrition. Fixed staffing replaces every departure at H. Both policies
    resume unrestricted adjustment at the end of the specified interval.
    """
    return _floor_costs(q, years, panels)[0]


def retention_bounds(
    q: float, years: float, panels: int = 256, *, incremental: bool = False
) -> tuple[Interval, Interval]:
    """PV cost intervals for staffing floors allowing expansion, at X = N = 1.

    Returns ((attrition, attrition), (fixed_low, fixed_high)) in fractions of
    initial annual labor cost. The floors are exp(-delta*s) and 1 until year T.
    The first floor is solved exactly by clipping the free path. The second
    has a feasible upper bound that omits the prescribed path's hiring loss.
    Set incremental=True to bound the difference from the same floor without
    AI. Endpoints use numerical quadrature and exclude numerical error margins.
    """
    _, attrition, fixed = _floor_costs(q, years, panels)
    if not incremental:
        return attrition, fixed
    if q == inf or years == 0:
        return (0.0, 0.0), (0.0, 0.0)
    _, base_attrition, base_fixed = _floor_costs(inf, years, panels)

    def difference(loss: Interval, baseline: Interval) -> Interval:
        return loss[0] - baseline[1], loss[1] - baseline[0]

    return difference(attrition, base_attrition), difference(fixed, base_fixed)


@lru_cache(maxsize=32)
def _floor_costs(q: float, years: float, panels: int) -> tuple[Interval, Interval, Interval]:
    # Each solve gives the two commitment costs and both floor intervals together.
    weights = simpson_weights(panels)
    if not isfinite(years) or years < 0:
        raise ValueError("Require a finite nonnegative horizon")
    tech = Technology(q)
    if years == 0:
        return (0.0, 0.0), (0.0, 0.0), (0.0, 0.0)
    low, high = hours_band(BASE, tech)
    fire, hire = tech.workload(log(low))[0], tech.workload(log(high))[0]

    def marginal(y: float) -> float:
        return tech.marginal_profit(tech.log_hours(y, tolerance=1e-13, steps=12))

    # Integrate in x = sqrt(s). The 2x Jacobian cancels the 1/2 from erfc.
    # At x = 0 the integrand vanishes regardless of the threshold.
    dx = sqrt(years) / panels
    times: list[tuple[float, float, float]] = []
    for i in range(1, panels + 1):
        x = i * dx
        s = x * x
        weight = weights[i] * dx * x * exp(-RATE * s) / 3
        times.append((s, 1 / sqrt(2 * VAR * s), weight))

    def occupation(z: float, drift: float) -> float:
        """Discounted time spent below z by drift*s + nu*W_s."""
        return sum(w * erfc((drift * s - z) * scale) for s, scale, w in times)

    radius = 12 * BASE.volatility * sqrt(years) + (DRIFT + VAR) * years

    def grid(left: float, right: float) -> Iterator[tuple[float, float, float]]:
        # Split at zero and at the 12-sigma envelope to resolve short horizons.
        cuts = [left] + [z for z in (-radius, 0.0, radius) if left < z < right] + [right]
        for a, b in pairwise(cuts):
            step = (b - a) / panels
            for i in range(panels + 1):
                yield a + i * step, weights[i] * step / 3, step if i < panels else 0.0

    # H-D(y) is the integral of D'(z) over the band above y. Use RK4 from
    # D(fire)=-F, D'(fire)=0 to obtain D' for the replacement-cost term.
    def second_derivative(z: float, value: float, slope: float) -> float:
        return 2 * (DISCOUNT * value - DRIFT * slope - marginal(z)) / VAR

    value, slope = -BASE.firing, 0.0
    replacement = 0.0
    for z, weight, dz in grid(fire, hire):
        replacement += weight * slope * occupation(z, -VAR / 2)
        if not dz:
            continue
        k1 = second_derivative(z, value, slope)
        p2 = slope + dz * k1 / 2
        k2 = second_derivative(z + dz / 2, value + dz * slope / 2, p2)
        p3 = slope + dz * k2 / 2
        k3 = second_derivative(z + dz / 2, value + dz * p2 / 2, p3)
        p4 = slope + dz * k3
        k4 = second_derivative(z + dz, value + dz * p3, p4)
        value += dz * (slope + 2 * p2 + 2 * p3 + p4) / 6
        slope += dz * (k1 + 2 * k2 + 2 * k3 + k4) / 6

    if max(abs(value - HIRE), abs(slope)) > 1e-6:
        raise ArithmeticError("Check resolution of the marginal-value equation")

    # Integrate the negative HJB residual outside the band. Weighting by
    # X_s = N_s exp(y_s) shifts each Gaussian drift by nu^2 (E[X_s] = 1).
    # Reflect the hiring tail about zero to compute its survival probability.
    def residual(sign: int, left: float, right: float, bound: float) -> Interval:
        wait = fixed = 0.0
        if left >= right:
            return wait, fixed
        for z, weight, _ in grid(left, right):
            gap = weight * exp(-z) * sign * (DISCOUNT * bound - marginal(z))
            wait += gap * occupation(sign * z, sign * (DRIFT + VAR))
            fixed += gap * occupation(sign * z, sign * VAR / 2)
        return wait, fixed

    # At any N above the floor the firing component of -R weakly increases.
    # Hiring and firing also incur nonnegative intervention losses. This gives
    # a common lower bound, attained for the attrition floor.
    fire_wait, fire_fixed = residual(1, -radius, fire, -BASE.firing)
    hire_wait, hire_fixed = residual(-1, hire, radius, HIRE)
    wait = fire_wait + hire_wait
    fixed = fire_fixed + BASE.attrition * replacement + hire_fixed

    # For the fixed floor, integrate H d(N-1) by parts and use V_N <= H at T.
    # Ignoring subsequent dismissal costs, the gain from extra staff is at
    # most the discounted pointwise profit gain net of (r+delta)H per job.
    # L^B = D_B + P_B + hire_fixed. The same tail above y_H enters U_B,
    # so it cancels in L^B - U_B. Here extra = U_B - hire_fixed integrates
    # only from y_* (where m = (r+delta)H) to y_H.
    start = tech.workload(log1p(DISCOUNT * HIRE / tech.fixed_cost) / tech.power)[0]
    extra = 0.0
    if start < min(hire, radius):
        for z, weight, _ in grid(start, min(hire, radius)):
            gap = weight * exp(-z) * (marginal(z) - DISCOUNT * HIRE)
            extra += gap * occupation(-z, -VAR / 2)
    lower = fire_fixed + max(0.0, BASE.attrition * replacement - extra)
    # On the clipped path, discretionary adjustments occur at free boundaries.
    # The only extra intervention is forced replacement when the floor binds.
    upper = fire_fixed + BASE.attrition * replacement
    return (wait, fixed), (fire_wait, fire_wait), (lower, upper)

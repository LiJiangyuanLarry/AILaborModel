"""Discounted losses from deferring staff adjustments in the benchmark firm."""

from math import erfc, exp, inf, isfinite, log, log1p, sqrt

from src.research.bb import Regime
from src.research.bb_ai import Technology, hours_band

BASE = Regime(0, 0.1, 0.02, 0, 0.05)
RATE, HIRE = 0.15, 0.083
DISCOUNT = RATE + BASE.attrition
VAR = BASE.volatility**2
DRIFT = BASE.attrition - VAR / 2
Interval = tuple[float, float]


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

    def difference(loss, baseline):
        return loss[0] - baseline[1], loss[1] - baseline[0]

    return difference(attrition, base_attrition), difference(fixed, base_fixed)


def _floor_costs(q, years, panels):
    if not isinstance(panels, int) or panels < 2 or panels % 2:
        raise ValueError("Use an even number of Simpson panels")
    if not isfinite(years) or years < 0:
        raise ValueError("Require a finite nonnegative horizon")
    tech = Technology(4, q)
    if years == 0:
        return (0.0, 0.0), (0.0, 0.0), (0.0, 0.0)
    low, high = hours_band(BASE, tech)
    fire, hire = tech.workload(log(low))[0], tech.workload(log(high))[0]

    def marginal(y):
        u = 0.0
        for _ in range(12):
            workload, slope = tech.workload(u)
            if abs(workload - y) < 1e-13:
                return tech.marginal_profit(u)
            u -= (workload - y) / slope
        raise ArithmeticError("Hours did not converge")

    def simpson(i):
        return 1 if i in (0, panels) else 2 + 2 * (i % 2)

    # Integrate in x = sqrt(s). The 2x Jacobian cancels the 1/2 from erfc.
    # At x = 0 the integrand vanishes regardless of the threshold.
    dx = sqrt(years) / panels
    times = []
    for i in range(1, panels + 1):
        x = i * dx
        s = x * x
        weight = simpson(i) * dx * x * exp(-RATE * s) / 3
        times.append((s, 1 / sqrt(2 * VAR * s), weight))

    def occupation(z, drift):
        """Discounted time spent below z by drift*s + nu*W_s."""
        return sum(w * erfc((drift * s - z) * scale) for s, scale, w in times)

    radius = 12 * BASE.volatility * sqrt(years) + (DRIFT + VAR) * years

    def grid(left, right):
        # Split at zero and at the 12-sigma envelope to resolve short horizons.
        cuts = [left] + [z for z in (-radius, 0.0, radius) if left < z < right] + [right]
        for a, b in zip(cuts, cuts[1:]):
            step = (b - a) / panels
            for i in range(panels + 1):
                yield a + i * step, simpson(i) * step / 3, step if i < panels else 0.0

    # H-D(y) is the integral of D'(z) over the band above y. Use RK4 from
    # D(fire)=-F, D'(fire)=0 to obtain D' for the replacement-cost term.
    def second_derivative(z, value, slope):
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
    def residual(sign, left, right, bound):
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
    # This is the hiring tail extended down to m(y*)=(r+delta)H.
    start = tech.workload(0.5 * log1p(2 * DISCOUNT * HIRE))[0]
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

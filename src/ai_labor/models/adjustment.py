"""Employment adjustment and turnover under stochastic product demand."""

from dataclasses import dataclass, replace
from functools import lru_cache
from math import exp, expm1, inf, isfinite, log

from scipy.optimize import least_squares

from ai_labor.numerics import simpson_weights
from ai_labor.parameters import BENCHMARK, Regime

from .job_hours import employment_band
from .technology import LaborTechnology

type _Pair = tuple[float, float]


def boundary_kernels(y: float, band: _Pair, roots: _Pair) -> _Pair:
    """K_F and K_H up to positive constants, scaled at their own endpoints."""
    low, high = band
    positive, negative = roots
    gap = positive - negative
    return (
        exp(-positive * (y - low)) * -expm1(-gap * (high - y)),
        exp(-negative * (y - high)) * -expm1(-gap * (y - low)),
    )


@lru_cache(maxsize=128)
def hours_band(
    regime: Regime,
    tech: LaborTechnology,
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
    panels: int = 4096,
) -> tuple[float, float]:
    """Solve the two moment equations subject to the firing and hiring inequalities."""
    weights = simpson_weights(panels)
    growth = regime.demand + (tech.demand_elasticity - 1) * regime.productivity
    costs = (hiring, regime.firing, regime.attrition)
    if not all(isfinite(v) for v in (growth, rate, regime.volatility, *costs)):
        raise ValueError("Regime and adjustment parameters must be finite")
    if regime.volatility <= 0 or rate <= max(growth, 0) or min(costs) < 0:
        raise ValueError("Check volatility, discounting, attrition and adjustment costs")
    discount = rate + regime.attrition
    if discount * regime.firing >= tech.fixed_cost:
        raise ValueError("A finite firing boundary requires (r + attrition) F < C(0)")
    if hiring == regime.firing == 0:
        return 1.0, 1.0
    # Dividing the marginal equation by c scales H and F by 1/c. Use the c=1
    # no-AI solution as a seed only: a linear wage term changes the workload map.
    share = tech.curvature_share
    seed = replace(regime, firing=regime.firing / share)
    hire_n, fire_n = employment_band(seed, tech.power, tech.mu, rate, hiring / share)
    elasticity = (1 - tech.mu) / (tech.power - tech.mu)
    low, high = -elasticity * log(fire_n), -elasticity * log(hire_n)
    if tech.has_labor_only_band:
        return exp(low), exp(high)
    state = Regime(growth, regime.volatility, regime.attrition, 0, regime.firing)
    roots = state.workload_roots(rate)
    tolerance = 1e-11
    # Cluster nodes when the far endpoint weight falls below the tolerance.
    # Refining the grid then preserves the change of variable.
    log_cutoff = -log(tolerance)

    def integrals(left: float, right: float, y_low: float, y_high: float) -> tuple[float, float]:
        # The two kernels share all technology evaluations on a uniform grid.
        positive, negative = roots
        step = (right - left) / panels
        if max(positive, -negative) * (y_high - y_low) <= log_cutoff:
            first = second = 0.0
            for i, weight in enumerate(weights):
                point = left + i * step
                y, slope = tech.workload(point)
                profit = tech.marginal_profit(point)
                first += weight * exp(-positive * (y - y_low)) * profit * slope
                second += weight * exp(-negative * (y - y_high)) * profit * slope
            return first, second

        # Resolve narrow kernels with a cubic change of variable from the dominant end.
        def integral(root: float, anchor: float) -> float:
            concentrate = abs(root * (y_high - y_low)) > log_cutoff
            total = 0.0
            for i, weight in enumerate(weights):
                factor: float = weight
                if concentrate:
                    t = i / panels
                    offset = (right - left) * t**3
                    point = left + offset if root > 0 else right - offset
                    factor *= 3 * t**2
                else:
                    point = left + i * step
                y, slope = tech.workload(point)
                total += factor * exp(-root * (y - anchor)) * tech.marginal_profit(point) * slope
            return total

        return integral(positive, y_low), integral(negative, y_high)

    def equation(
        root: float, left: float, right: float, total: float
    ) -> tuple[float, float, float]:
        # Scale each moment at its dominant endpoint.
        y_low, slope_low = tech.workload(left)
        y_high, slope_high = tech.workload(right)
        anchor = y_low if root > 0 else y_high
        weight_low = exp(-root * (y_low - anchor))
        weight_high = exp(-root * (y_high - anchor))
        step = (right - left) / panels
        residual = root * step * total / 3 + discount * (
            regime.firing * weight_low + hiring * weight_high
        )
        d_low = (
            -root * weight_low * slope_low * (tech.marginal_profit(left) + discount * regime.firing)
        )
        d_high = root * weight_high * slope_high * (tech.marginal_profit(right) - discount * hiring)
        # The scale exp(root * anchor) also varies with the corresponding endpoint.
        if root > 0:
            d_low += root * slope_low * residual
        else:
            d_high += root * slope_high * residual
        return residual, d_low, d_high

    # SciPy asks for the residuals and Jacobian separately at the same point.
    @lru_cache(maxsize=1)
    def system(left: float, right: float) -> tuple[_Pair, tuple[_Pair, _Pair]]:
        f, h = integrals(left, right, tech.workload(left)[0], tech.workload(right)[0])
        first, a, b = equation(roots[0], left, right, f)
        second, c, d = equation(roots[1], left, right, h)
        return (first, second), ((a, b), (c, d))

    fire_limit = tech.log_hours_at_marginal_profit(-discount * regime.firing)
    hire_limit = tech.log_hours_at_marginal_profit(discount * hiring)
    result = least_squares(
        lambda u: system(*map(float, u))[0],
        (low, high),
        jac=lambda u: system(*map(float, u))[1],
        bounds=((-inf, hire_limit), (fire_limit, inf)),
        method="trf",
        ftol=1e-13,
        xtol=1e-13,
        gtol=1e-14,
    )
    low, high = result.x
    if (
        result.success
        and max(abs(result.fun)) < tolerance
        and tech.marginal_profit(low) < -discount * regime.firing
        and tech.marginal_profit(high) > discount * hiring
    ):
        return exp(low), exp(high)
    raise ArithmeticError("The hours boundaries did not converge")


def adjustment_rates(
    regime: Regime,
    tech: LaborTechnology,
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
    panels: int = 4096,
) -> tuple[float, float]:
    """Long-run mean of active firings and hires per current employee per year.

    Each flow is divided by the contemporaneous workforce before time averaging.
    The initial jump and natural departures are excluded.
    """
    low, high = hours_band(regime, tech, rate, hiring, panels)
    width = tech.workload(log(high))[0] - tech.workload(log(low))[0]
    if width <= 0:
        raise ValueError("Proportional adjustment rates require a positive band width")
    variance = regime.volatility**2
    growth = regime.demand + (tech.demand_elasticity - 1) * regime.productivity
    drift = growth + regime.attrition - variance / 2
    if drift == 0:
        flow = variance / (2 * width)
        return flow, flow
    # The larger flow is stable even for a very large absolute drift.
    exponent = -2 * abs(drift) * width / variance
    larger = -abs(drift) / expm1(exponent)
    smaller = larger * exp(exponent)
    return (smaller, larger) if drift > 0 else (larger, smaller)


@dataclass(frozen=True)
class Decision:
    """Headcounts and schedules relative to the initial workforce and standard week."""

    target: float
    jobs: float
    hours: float
    desired: float
    lower: float
    upper: float


def adjust(tech: LaborTechnology, band: tuple[float, float], state: float = 0.0) -> Decision:
    """Project desired hours onto the inaction band, adjusting employment at an endpoint."""
    low, high = band
    desired = exp(tech.log_hours(state))
    hours = min(high, max(low, desired))
    jobs = 1.0 if hours == desired else exp(state - tech.workload(log(hours))[0])
    target = exp(state - tech.workload(0)[0])
    return Decision(target, jobs, hours, desired, low, high)

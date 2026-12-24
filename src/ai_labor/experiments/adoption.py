"""Immediate adjustment after access to AI and the two price thresholds."""

from dataclasses import dataclass, replace
from math import inf, log, sumprod

from ai_labor.models.adjustment import adjust, boundary_kernels, hours_band
from ai_labor.models.technology import Technology
from ai_labor.numerics import bisect, simpson_weights
from ai_labor.parameters import BASE, BENCHMARK, REGIMES, WEEK, Regime

from .results import Adoption, CurvePoint, Impact, Thresholds

CASES = {"illustration": BASE, "FR_1": REGIMES["FR"][0], "UK_2": REGIMES["UK"][1]}
PRICES = (inf, 2.0, 1.5, 1.25, 1.0, 0.8)


def impact(
    regime: Regime,
    price: float,
    *,
    power: float = BENCHMARK.power,
    sigma: float = BENCHMARK.substitution,
    panels: int = 512,
    curvature_share: float = BENCHMARK.curvature_share,
    state: float = 0.0,
    initial_week: float = WEEK,
) -> Impact:
    """Adjust at post-shock log(X/N0), indexing quantities to the pre-shock week."""
    if not 0 < initial_week < inf:
        raise ValueError("The initial workweek must be finite and positive")
    tech = Technology(price, substitution=sigma, power=power, curvature_share=curvature_share)
    band = hours_band(regime, tech, panels=panels)
    decision = adjust(tech, band, state)
    services, bundle = tech.production(decision.jobs * decision.hours, decision.hours)
    scale = 100 * WEEK / initial_week
    return Impact(
        regime=regime,
        initial_week=initial_week,
        target_jobs=100 * decision.target,
        jobs=100 * decision.jobs,
        weekly_hours=WEEK * decision.hours,
        retained_hours=WEEK * decision.desired,
        firing_hours=WEEK * decision.lower,
        hiring_hours=WEEK * decision.upper,
        ai_services=scale * services,
        output=scale * bundle,
    )


def adoption_grid(
    substitutions: tuple[float, ...] = (1.5, 2.5, BENCHMARK.substitution),
) -> list[Adoption]:
    """Three regimes and six prices for each chosen substitution elasticity."""
    return [
        Adoption(case, regime, sigma, price, impact(regime, price, sigma=sigma, panels=4096))
        for case, regime in CASES.items()
        for sigma in substitutions
        for price in PRICES
    ]


@dataclass(frozen=True)
class Displacement:
    """Displacement by weekly hours, densities per hour and their weighted means."""

    hours: list[float]
    local: list[float]
    firing: list[float]
    hiring: list[float]
    xi_f: float
    xi_h: float


def displacement(price: float = 1.0, panels: int = 512) -> Displacement:
    """Integrate the boundary responses on a uniform grid in actual weekly hours."""
    tech = Technology(price)
    low, high = hours_band(BASE, tech)
    band = (tech.workload(log(low))[0], tech.workload(log(high))[0])
    growth = BASE.demand + (tech.demand_elasticity - 1) * BASE.productivity
    roots = replace(BASE, demand=growth, productivity=0).workload_roots(BENCHMARK.rate)
    weights = simpson_weights(panels)
    step = (high - low) / panels
    hours, local, firing, hiring = [], [], [], []
    for i in range(panels + 1):
        h = low + step * i if i < panels else high
        y, _ = tech.workload(log(h))
        k_f, k_h = boundary_kernels(y, band, roots)
        # m_y dy is proportional to h^(p-1) dh. Normalize in hours, not standard weeks.
        slope = h ** (tech.power - 1)
        odds = (tech.marginal_cost(h) / price) ** (tech.substitution - 1)
        hours.append(WEEK * h)
        local.append((tech.substitution - tech.demand_elasticity) * odds / (1 + odds))
        firing.append(k_f * slope)
        hiring.append(k_h * slope)

    def normalize(values: list[float]) -> tuple[list[float], float]:
        mass = sumprod(weights, values)
        mean = sumprod(weights, [v * a for v, a in zip(values, local, strict=True)]) / mass
        return [v * 3 / (mass * step * WEEK) for v in values], mean

    firing, xi_f = normalize(firing)
    hiring, xi_h = normalize(hiring)
    return Displacement(hours, local, firing, hiring, xi_f, xi_h)


def thresholds() -> Thresholds:
    def fires(price: float) -> bool:
        point = impact(BASE, price)
        return point.retained_hours < point.firing_hours

    def jobs_dominate(price: float) -> bool:
        point = impact(BASE, price)
        return point.lost > point.shorter

    firing = bisect(fires, 0.8, 2.0, 35)
    equal = bisect(jobs_dominate, 0.8, firing, 35)
    point = impact(BASE, equal)
    if abs(point.lost - point.shorter) * WEEK > 1e-5 or not 0.8 < equal < firing < 2:
        raise ArithmeticError("Expected both crossings in the plotted price range")
    return Thresholds(firing, equal)


def price_curve(crossings: Thresholds, extra_prices: tuple[float, ...]) -> list[CurvePoint]:
    """Include the kinks themselves so interpolation preserves both regime changes."""
    prices = [0.8 + i / 100 for i in range(121)]
    prices.extend((crossings.firing, crossings.equal, *extra_prices))
    return [CurvePoint(q, impact(BASE, q)) for q in sorted(prices)]


def firing_curve() -> list[CurvePoint]:
    """Include the cost at which the firm first retains its entire workforce."""

    def outcome(cost: float) -> Impact:
        return impact(replace(BASE, firing=cost), 1.0)

    costs = [i / 400 for i in range(121)]
    threshold = bisect(lambda cost: outcome(cost).jobs < 100, costs[0], costs[-1], 35)
    costs.append(threshold)
    return [CurvePoint(cost, outcome(cost)) for cost in sorted(costs)]

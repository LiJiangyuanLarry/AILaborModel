"""Immediate adjustment after access to AI and the two price thresholds."""

from dataclasses import replace
from math import inf

from ai_labor.models.adjustment import adjust, hours_band
from ai_labor.models.technology import Technology
from ai_labor.numerics import bisect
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

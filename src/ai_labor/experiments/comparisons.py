"""Demand contractions matched to the hours employers would choose at fixed staffing."""

from dataclasses import dataclass, replace
from math import exp, expm1, inf, log
from typing import NamedTuple

from ai_labor.models.adjustment import hours_band
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE, BENCHMARK, WEEK

from .adoption import impact
from .commitments import flow_costs
from .results import CurvePoint


class Matched(NamedTuple):
    retained_hours: float
    demand_jobs: float
    ai_jobs: float
    demand_hours: float
    ai_hours: float
    demand_loss: float
    ai_loss: float
    old_boundary_jobs: float


def matched_outcomes(
    price: float,
    *,
    power: float = BENCHMARK.power,
    sigma: float = BENCHMARK.substitution,
    curvature_share: float = BENCHMARK.curvature_share,
    panels: int = 4096,
) -> Matched:
    """Annualized losses in percent, matching on the schedule at inherited headcount."""
    tech = Technology(price, substitution=sigma, power=power, curvature_share=curvature_share)
    if sigma <= tech.demand_elasticity:
        raise ValueError("The comparison requires substitution above demand elasticity")
    labor = replace(tech, ai_price=inf)
    ai = impact(
        BASE, price, power=power, sigma=sigma, curvature_share=curvature_share, panels=panels
    )
    state = labor.workload(log(ai.retained_hours / WEEK))[0]
    demand = impact(
        BASE,
        inf,
        power=power,
        sigma=sigma,
        curvature_share=curvature_share,
        panels=panels,
        state=state,
    )
    if abs(demand.retained_hours - ai.retained_hours) > 1e-9:
        raise ArithmeticError("The two conditional schedules differ")
    old = 100 * min(1, exp(-tech.workload(log(demand.firing_hours / WEEK))[0]))
    return Matched(
        ai.retained_hours,
        demand.jobs,
        ai.jobs,
        demand.weekly_hours,
        ai.weekly_hours,
        100 * flow_costs(labor, state, demand).waiting,
        100 * flow_costs(tech, 0, ai).waiting,
        old,
    )


def price_for_week(week: float) -> float:
    """Find the AI price making the conditional schedule optimal at X=N0=1."""
    if not 0 < week <= WEEK:
        raise ValueError(f"The retained workweek must be in (0, {WEEK:g}]")
    if week == WEEK:
        return inf
    labor = Technology(inf)
    h = week / WEEK
    sigma, epsilon = labor.substitution, labor.demand_elasticity
    # At y=0 the CES term offsets the labor-only log workload.
    y, _ = labor.workload(log(h))
    odds = expm1(-y * (sigma - 1) / (sigma - epsilon))
    return labor.marginal_cost(h) / odds ** (1 / (sigma - 1))


def matched_cases() -> list[tuple[float, Matched]]:
    return [(q, matched_outcomes(q)) for q in (1.5, price_for_week(38), 1.25, 1.0, 0.8)]


@dataclass(frozen=True)
class DemandPoint:
    retained_hours: float
    ai_jobs: float
    ai_hours: float
    demand_jobs: float
    demand_hours: float


def demand_floor() -> float:
    low, _ = hours_band(BASE, Technology(inf))
    return WEEK * low


def demand_curve(prices: list[CurvePoint]) -> list[DemandPoint]:
    """Hold the conditional schedule fixed when matching a demand contraction."""
    labor = Technology(inf)
    floor = demand_floor()
    boundary, _ = labor.workload(log(floor / WEEK))
    curve: list[DemandPoint] = []
    for point in prices:
        outcome = point.outcome
        retained = outcome.retained_hours
        hours = max(floor, retained)
        state, _ = labor.workload(log(retained / WEEK))
        jobs = 100 * exp(min(0.0, state - boundary))
        curve.append(DemandPoint(retained, outcome.jobs, outcome.weekly_hours, jobs, hours))
    return curve

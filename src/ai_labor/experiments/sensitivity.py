"""Alternative costs, initial schedules, elasticities, and productivity shocks."""

from dataclasses import dataclass, replace
from math import inf, log
from typing import NamedTuple

from ai_labor.models.adjustment import hours_band
from ai_labor.models.counterexample import Outcome, counterexample
from ai_labor.models.technology import Technology
from ai_labor.numerics import bisect
from ai_labor.parameters import BASE, BENCHMARK, WEEK

from .adoption import impact
from .results import Impact


class InitialConditions(NamedTuple):
    price: float
    output_gain: float
    jobs: float
    weekly_hours: float
    shorter: float


def initial_conditions(week: float) -> InitialConditions:
    """Firing threshold and percentage output gain relative to the initial week."""
    labor = Technology(inf)
    state = labor.workload(log(week / WEEK))[0]
    low, high = hours_band(BASE, labor)
    if not low < week / WEEK < high:
        raise ValueError("Starting schedule outside the no-AI band")

    def threshold_gap(q: float) -> tuple[float, float]:
        tech = replace(labor, ai_price=q)
        floor, _ = hours_band(BASE, tech, panels=512)
        return tech.workload(log(floor))[0] - state, floor

    right = 2.0
    for _ in range(30):
        if threshold_gap(right)[0] <= 0:
            break
        right *= 2
    else:
        raise ArithmeticError("Could not bracket the firing threshold")
    q = bisect(lambda price: threshold_gap(price)[0] > 0, 0.5, right, 36)
    gap, floor = threshold_gap(q)
    if abs(gap) > 1e-8:
        raise ArithmeticError("The firing threshold is outside the search range")
    _, quantity = replace(labor, ai_price=q).production(floor, floor)
    result = impact(BASE, 1, state=state, initial_week=week, panels=4096)
    return InitialConditions(
        q,
        100 * (quantity * WEEK / week - 1),
        result.jobs,
        result.weekly_hours,
        result.shorter * week,  # Weekly hours saved per 100 initial employees.
    )


@dataclass(frozen=True)
class CostCase:
    power: float
    curvature: float
    fixed_cost: float
    outcome: Impact


def cost_cases() -> list[CostCase]:
    # First vary the linear component at p=2, then hold C(0)=1/4 fixed.
    cases = ((2, 1), (2, 0.5), (2, 0.25), (2, 0.1), (2, 0.05), (1.5, 0.75), (4, 1 / 3))
    return [
        CostCase(
            p,
            c,
            Technology(1, power=p, curvature_share=c).fixed_cost,
            impact(BASE, 1, power=p, curvature_share=c, panels=4096),
        )
        for p, c in cases
    ]


@dataclass(frozen=True)
class Variation:
    firing: float
    power: float
    substitution: float
    outcome: Impact


def variations() -> list[Variation]:
    firing, p, elasticity = BASE.firing, BENCHMARK.power, BENCHMARK.substitution
    cases = (
        (firing, p, elasticity),
        (0.15, p, elasticity),
        (0.25, p, elasticity),
        (firing, 1.25, elasticity),
        (firing, 4, elasticity),
        (firing, p, 3),
        (firing, p, 6),
    )
    return [
        Variation(
            cost,
            power,
            sigma,
            impact(replace(BASE, firing=cost), 1, power=power, sigma=sigma, panels=4096),
        )
        for cost, power, sigma in cases
    ]


def starting_weeks() -> list[tuple[float, InitialConditions]]:
    return [(week, initial_conditions(week)) for week in (38, 38.5, 39, 40, 41)]


def productivity_cases() -> list[tuple[float, Impact]]:
    """Joint AI and productivity shock. X/N0 scales with productivity to epsilon - 1."""
    exponent = BENCHMARK.mu / (1 - BENCHMARK.mu)
    cases = []
    for factor in (1, 1.1, 1.15, 1.25, 1.3, 1.5):
        outcome = impact(BASE, 1, state=exponent * log(factor), panels=4096)
        # The state determines inputs; physical output is A times the CES bundle.
        cases.append((factor, replace(outcome, output=factor * outcome.output)))
    return cases


@dataclass(frozen=True)
class VariableElasticityCase:
    curvature: float
    price: float
    outcome: Outcome


def variable_elasticity_cases() -> list[VariableElasticityCase]:
    return [
        VariableElasticityCase(c, q, counterexample(q, panels=2048, curvature_share=c))
        for c, prices in ((0.5, (1.0, 0.6, 0.35, 0.20)), (0.02, (0.70, 0.50, 0.20)))
        for q in prices
    ]

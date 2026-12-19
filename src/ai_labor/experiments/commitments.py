"""Flow losses and discounted policy costs relative to annual labor cost."""

from dataclasses import dataclass
from math import exp, inf
from typing import NamedTuple

from ai_labor.models.retention import DISCOUNT, Interval, retention_bounds, retention_costs
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE, WEEK

from .adoption import impact
from .results import Impact


class InitialCosts(NamedTuple):
    equal_work: float
    operating: float
    waiting: float


def _profit(tech: Technology, state: float, jobs: float, hours: float) -> float:
    """Operating profit per initial employee, with the optimal AI input."""
    services, quantity = tech.production(jobs * hours, hours)
    payment = 0.0 if tech.ai_price == inf else tech.ai_price * services
    revenue = exp((1 - tech.mu) * state) * quantity**tech.mu / tech.mu
    return revenue - jobs * tech.cost(hours) - payment


def flow_costs(tech: Technology, state: float, outcome: Impact) -> InitialCosts:
    """Costs of sharing realized work, reoptimizing with all employees and waiting."""
    n, h = outcome.jobs / 100, outcome.weekly_hours / WEEK
    equal_work = tech.cost(n * h) - n * tech.cost(h)
    operating = _profit(tech, state, n, h) - _profit(tech, state, 1, outcome.retained_hours / WEEK)
    waiting = operating - DISCOUNT * BASE.firing * (1 - n)
    return InitialCosts(equal_work, operating, waiting)


def initial_costs(price: float) -> InitialCosts:
    tech = Technology(price)
    return flow_costs(tech, 0, impact(BASE, price, panels=4096))


@dataclass(frozen=True)
class Commitment:
    price: float
    initial: InitialCosts
    quarter: Interval
    year: Interval


@dataclass(frozen=True)
class Floor:
    price: float
    fixed: Interval
    fixed_change: Interval
    quarter_change: Interval
    attrition: float
    attrition_change: float


def policy_comparison() -> tuple[list[Commitment], list[Floor]]:
    commitments: list[Commitment] = []
    floors: list[Floor] = []
    for q in (inf, 1.5, 1.25, 1.0, 0.8):
        if q != inf:
            commitments.append(
                Commitment(q, initial_costs(q), retention_costs(q, 0.25), retention_costs(q, 1))
            )
        attrition, fixed = retention_bounds(q, 1)
        attrition_inc, fixed_inc = retention_bounds(q, 1, incremental=True)
        _, quarter_inc = retention_bounds(q, 0.25, incremental=True)
        floors.append(Floor(q, fixed, fixed_inc, quarter_inc, attrition[0], attrition_inc[0]))
    return commitments, floors

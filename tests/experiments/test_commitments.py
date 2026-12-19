from dataclasses import replace
from itertools import pairwise
from math import exp

import pytest

from ai_labor.experiments.adoption import impact
from ai_labor.experiments.commitments import flow_costs, initial_costs
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE, BENCHMARK, WEEK


def test_waiting_cost_increases_but_is_bounded() -> None:
    cases = [initial_costs(q) for q in (1.50, 1.25, 1, 0.8, 0.1)]
    assert cases[0] == (0, 0, 0)
    assert all(equal > operating > waiting > 0 for equal, operating, waiting in cases[1:])
    assert cases[2] == pytest.approx((0.01502065, 0.00846361, 0.007280), abs=5e-7)
    costs = [waiting for _, _, waiting in cases]
    assert costs[0] == 0
    assert all(x < y for x, y in pairwise(costs))
    assert costs[-1] < 0.5 - 0.17 * BASE.firing


@pytest.mark.parametrize(
    "firing,attrition,sigma,state",
    [(0.15, 0.02, 4, 0), (0.05, 0.1, 4, 0), (0.05, 0.02, 1.5, 0), (0.05, 0.1, 4, 1)],
)
def test_waiting_cost_uses_actual_adjustment(
    firing: float, attrition: float, sigma: float, state: float
) -> None:
    regime = replace(BASE, firing=firing, attrition=attrition)
    tech = Technology(1, substitution=sigma)
    x = impact(regime, 1, sigma=sigma, state=state)
    n = x.jobs / 100
    assert n != 1

    # Direct profit differences are well conditioned at this price.
    def profit(jobs: float, week: float) -> float:
        hours = week / WEEK
        services, bundle = tech.production(jobs * hours, hours)
        revenue = exp((1 - tech.mu) * state) * bundle**tech.mu / tech.mu
        return revenue - jobs * tech.cost(hours) - tech.ai_price * services

    gain = profit(n, x.weekly_hours) - profit(1, x.retained_hours)
    fee = firing * max(1 - n, 0) + BENCHMARK.hiring * max(n - 1, 0)
    costs = flow_costs(tech, state, x)
    assert costs.operating == pytest.approx(gain, abs=1e-12)
    assert costs.waiting == pytest.approx(gain - (BENCHMARK.rate + attrition) * fee, abs=1e-12)


def test_waiting_cost_at_very_low_prices() -> None:
    limit = Technology(1).fixed_cost - (BENCHMARK.rate + BASE.attrition) * BASE.firing
    costs = [initial_costs(q).waiting for q in (1e-8, 1e-10, 1e-11)]
    assert costs[0] < costs[1] < costs[2] < limit
    assert costs[-1] == pytest.approx(0.491499790676, abs=1e-11)

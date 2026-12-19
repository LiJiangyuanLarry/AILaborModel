from itertools import pairwise

import pytest

from ai_labor.experiments.commitments import initial_costs
from ai_labor.parameters import BASE


def test_waiting_cost_increases_but_is_bounded() -> None:
    cases = [initial_costs(q) for q in (1.50, 1.25, 1, 0.8, 0.1)]
    assert cases[0] == (0, 0, 0)
    assert all(equal > operating > waiting > 0 for equal, operating, waiting in cases[1:])
    assert cases[2] == pytest.approx((0.01502065, 0.00846361, 0.007280), abs=5e-7)
    costs = [waiting for _, _, waiting in cases]
    assert costs[0] == 0
    assert all(x < y for x, y in pairwise(costs))
    assert costs[-1] < 0.5 - 0.17 * BASE.firing

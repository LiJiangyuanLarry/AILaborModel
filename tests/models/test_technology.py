from math import log

import pytest

from ai_labor.models.technology import Technology


@pytest.mark.parametrize("c", [0.05, 0.25, 0.5, 1.0])
def test_cost_and_workload(c: float) -> None:
    tech = Technology(0.9, substitution=3.5, power=2.3, curvature_share=c)
    assert tech.cost(1) == pytest.approx(1)
    assert tech.marginal_cost(1) == pytest.approx(1)
    assert tech.cost(0) == tech.fixed_cost
    for h in (0.65, 1, 1.2):
        u = log(h)
        w = tech.marginal_cost(h)
        step = 1e-5
        assert w == pytest.approx((tech.cost(h + step) - tech.cost(h - step)) / (2 * step))
        assert tech.marginal_profit(u) == pytest.approx(h * w - tech.cost(h))
        _, slope = tech.workload(u)
        delta = tech.workload(u + step)[0] - tech.workload(u - step)[0]
        assert slope == pytest.approx(delta / (2 * step))

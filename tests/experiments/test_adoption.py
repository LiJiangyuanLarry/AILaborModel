from math import isclose, isinf

import pytest

from ai_labor.experiments.adoption import adoption_grid, impact, thresholds
from ai_labor.parameters import BASE


def test_all_inputs_and_first_order_conditions() -> None:
    rows = adoption_grid()
    assert len(rows) == 54
    for row in rows:
        sigma, q = row.substitution, row.price
        x = row.outcome
        n, h = x.jobs / 100, x.weekly_hours / 40
        labor, services = x.total_hours / 100, x.ai_services / 100
        rho = 1 - 1 / sigma
        quantity = (labor**rho + services**rho) ** (1 / rho)
        price = (1 + q ** (1 - sigma)) ** (1 / (1 - sigma))
        assert abs(x.target_jobs / 100 - price ** (sigma - 2.5)) < 1e-9
        assert abs(n * h - labor) < 2e-9
        assert isclose(quantity, x.output / 100, rel_tol=1e-8)
        assert abs(quantity ** (0.6 - rho) * labor ** (rho - 1) - h) < 1e-8
        if isinf(q):
            assert services == 0
        else:
            assert abs(quantity ** (0.6 - rho) * services ** (rho - 1) - q) < 1e-8
        assert x.firing_hours <= x.weekly_hours <= x.hiring_hours
        if n != 1:
            assert x.weekly_hours == (x.firing_hours if n < 1 else x.hiring_hours)
        if sigma == 2.5 or isinf(q):
            assert (n, h) == (1, 1)


def test_saved_hours_and_thresholds() -> None:
    previous_saved, previous_shorter = 0, float("inf")
    for q in (1.25, 1.1773439, 1.0, 0.8):
        outcome = impact(BASE, q)
        assert 40 * outcome.saved == pytest.approx(4000 - outcome.jobs * outcome.weekly_hours)
        assert outcome.saved > previous_saved
        assert 0 < outcome.shorter < previous_shorter
        previous_saved, previous_shorter = outcome.saved, outcome.shorter
    assert impact(BASE, 1.5).lost == pytest.approx(0)
    assert impact(BASE, 1.1773439).job_share == pytest.approx(50, abs=1e-4)
    crossings = thresholds()
    assert crossings.firing == pytest.approx(1.288795463, abs=1e-9)
    assert crossings.equal == pytest.approx(1.177343881, abs=1e-9)
    assert impact(BASE, crossings.firing - 1e-5).jobs < 100
    assert impact(BASE, crossings.firing + 1e-5).jobs == 100

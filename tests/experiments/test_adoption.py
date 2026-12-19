from math import inf, isclose, isinf, isnan, log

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


@pytest.mark.parametrize("price,sigma", [(inf, 4), (1, 2.5), (1, 1.5)])
def test_job_share_requires_positive_savings(price: float, sigma: float) -> None:
    x = impact(BASE, price, sigma=sigma)
    assert x.saved <= 0
    assert isnan(x.job_share)


@pytest.mark.parametrize("week", [0, -1, inf])
def test_invalid_initial_week(week: float) -> None:
    with pytest.raises(ValueError, match="initial workweek"):
        impact(BASE, 1, initial_week=week)


def test_hours_relative_to_inherited_week() -> None:
    state = 3.5 * log(38 / 40)
    x = impact(BASE, 1, state=state, initial_week=38)
    assert x.shorter == pytest.approx(-0.34162509, abs=1e-8)
    assert x.total_hours == pytest.approx(x.jobs * x.weekly_hours / 38)
    assert x.saved == pytest.approx(100 - x.total_hours)
    assert x.job_share > 100
    # The same post-shock state can also follow a demand contraction from 40 hours.
    demand = impact(BASE, 1, state=state)
    assert demand.shorter > 0
    assert demand.jobs == x.jobs
    assert x.output == pytest.approx(demand.output * 40 / 38)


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

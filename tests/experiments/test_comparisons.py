from math import inf, log

import pytest

from ai_labor.experiments.adoption import impact
from ai_labor.experiments.comparisons import matched_outcomes, price_for_week
from ai_labor.models.adjustment import hours_band
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE


def test_reversal_and_demand_counterfactual() -> None:
    # Match the hours firms would schedule if they kept every employee.
    demand_floor, _ = hours_band(BASE, Technology(float("inf"), substitution=4))
    previous_jobs, previous_hours = 100, 0
    for q in (1.25, 1.0, 0.8):
        x = impact(BASE, q)
        demand_hours = max(40 * demand_floor, x.retained_hours)
        demand_jobs = 100 * (x.retained_hours / demand_hours) ** 3.5
        assert x.jobs < demand_jobs
        assert x.weekly_hours > demand_hours
        assert x.jobs < previous_jobs and x.weekly_hours > previous_hours
        previous_jobs, previous_hours = x.jobs, x.weekly_hours
    x = impact(BASE, 1.5)
    assert x.jobs == pytest.approx(100)
    assert x.weekly_hours == x.retained_hours


@pytest.mark.parametrize("p,c,sigma", [(2, 1, 4), (2, 0.25, 4), (4, 1 / 3, 4), (1.5, 0.75, 6)])
def test_matched_comparison(p: float, c: float, sigma: float) -> None:
    for price in (1.5, 1.25, 1, 0.8):
        shared, nd, na, hd, ha, gd, ga, old = matched_outcomes(
            price, power=p, curvature_share=c, sigma=sigma, panels=512
        )
        assert nd + 1e-9 >= old >= na - 1e-9
        if na < 100:
            assert nd > na and hd < ha and nd * hd > na * ha and gd < ga
        else:
            assert (nd, hd, ha, gd, ga) == pytest.approx((100, shared, shared, 0, 0))


def test_retained_week_price_domain() -> None:
    assert price_for_week(40) == inf
    for week in (-1, 0, 41):
        with pytest.raises(ValueError):
            price_for_week(week)


def test_matched_38_hour_week_and_alternative_target() -> None:
    opening = matched_outcomes(price_for_week(38))
    assert opening == pytest.approx((38, 100, 98.81786, 38, 38.11446, 0, 0.04598, 100), abs=1e-5)
    shared, nd, na, _, _, gd, ga, old = matched_outcomes(1)
    assert (shared, nd - old, old - na, gd, ga) == pytest.approx(
        (36.83452, 1.81498, 2.07302, 0.54859, 0.72801), abs=1e-5
    )
    target = impact(BASE, 1).target_jobs
    alternative = impact(BASE, float("inf"), state=log(target / 100))
    assert alternative.target_jobs == pytest.approx(target)
    assert alternative.jobs < na < nd

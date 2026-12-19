"""Check the non-CES cost function and its two price responses independently."""

from dataclasses import astuple
from math import exp, inf, log, sqrt

import pytest

from ai_labor.models.adjustment import hours_band
from ai_labor.models.counterexample import VariableElasticity, counterexample
from ai_labor.models.retention import DISCOUNT
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE


@pytest.mark.parametrize("q", [0.2, 0.35, 1.0, 2.0])
def test_workload_from_conditional_labor_demand(q: float) -> None:
    tech = VariableElasticity(q)

    def price(w):
        return w * sqrt(2 / (1 + sqrt(1 + 4 * (w / q) ** 4)))

    for u in (-0.15, 0.0, 0.1):
        h = exp(u)
        w = (1 + h) / 2
        step = 1e-5
        p_w = (price(w + step) - price(w - step)) / (2 * step)
        y, slope, a = tech.state(u)
        assert exp(y) * p_w / price(w) ** 2 == pytest.approx(h, abs=1e-8)
        up = tech.workload(u + step)[0]
        down = tech.workload(u - step)[0]
        assert slope == pytest.approx((up - down) / (2 * step), abs=1e-9)
        cheaper = VariableElasticity(q * exp(-step)).workload(u)[0]
        dearer = VariableElasticity(q * exp(step)).workload(u)[0]
        assert a == pytest.approx((cheaper - dearer) / (2 * step), abs=1e-9)


@pytest.mark.parametrize("q", [0.2, 0.35, 1.0, 2.0])
def test_kernels_against_boundary_differences(q: float) -> None:
    point = counterexample(q)
    fine = counterexample(q, panels=2048)
    assert astuple(point) == pytest.approx(astuple(fine), abs=1e-9)
    step = 1e-5
    down = counterexample(q * exp(-step))
    up = counterexample(q * exp(step))
    assert point.xi_f == pytest.approx((down.y_f - up.y_f) / (2 * step), abs=1e-8)
    assert point.xi_h == pytest.approx((down.y_h - up.y_h) / (2 * step), abs=1e-8)
    # These bounds locate the whole band on one side of z = 1/4.
    if q < (1 + point.h_f) / 2 * (4 / 15) ** 0.25:
        assert point.a_f > point.xi_f > point.xi_h > point.a_h > 0
    else:
        assert q > (1 + point.h_h) / 2 * (4 / 15) ** 0.25
        assert 0 < point.a_f < point.xi_f < point.xi_h < point.a_h


def test_impact_and_low_price_counterexample() -> None:
    initial = counterexample(inf)
    no_ai = Technology(inf, substitution=3, mu=0.5, curvature_share=0.5)
    assert (initial.h_f, initial.h_h) == pytest.approx(hours_band(BASE, no_ai))
    assert (initial.jobs, initial.weekly_hours) == (1, 40)
    inactive = counterexample(2)
    assert inactive.jobs == 1
    assert inactive.h_f < inactive.weekly_hours / 40 < 1
    first, second = counterexample(0.35), counterexample(0.2)
    for point in (first, second):
        assert 0 < point.y_f < point.y_h
        assert point.jobs == pytest.approx(exp(-point.y_f))
        assert point.weekly_hours == pytest.approx(40 * point.h_f)
    assert second.jobs < first.jobs < 1
    assert second.weekly_hours < first.weekly_hours
    assert second.h_h > first.h_h
    assert second.y_h - second.y_f < first.y_h - first.y_f


def test_no_minimum_at_the_crossing() -> None:
    c, q = 0.02, 0.7
    tech = VariableElasticity(q, curvature_share=c)
    # m(f) < -lambda F gives this bound without solving the free boundary problem.
    upper = sqrt(1 - DISCOUNT * BASE.firing / tech.fixed_cost)
    assert tech.workload(log(upper))[0] < 0
    assert q < (1 - c) * (4 / 15) ** 0.25
    inactive, first, second = (counterexample(p, curvature_share=c) for p in (q, 0.5, 0.2))
    assert inactive.jobs == 1 > first.jobs > second.jobs
    assert inactive.weekly_hours > first.weekly_hours > second.weekly_hours

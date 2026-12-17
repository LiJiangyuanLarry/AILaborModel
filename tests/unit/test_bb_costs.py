"""Checks for the mixed linear and convex hours cost in the BB--AI model."""

from dataclasses import replace
from math import exp, inf, log

import pytest

from src.research.bb import REGIMES, Regime
from src.research.bb_ai import Technology, hours_band

BASE = Regime(0, 0.10, 0.02, 0, 0.05)


@pytest.mark.parametrize("c", [0.05, 0.25, 0.5, 1.0])
def test_cost_and_workload(c):
    tech = Technology(3.5, 0.9, power=2.3, curvature_share=c)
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


@pytest.mark.parametrize(
    "c, expected_jobs, expected_week, expected_share",
    [
        (1.00, 86.076642, 38.180474, 78.050872),
        (0.50, 87.767760, 36.785758, 63.429069),
        (0.25, 90.922602, 34.691316, 42.930546),
        (0.10, 99.694782, 30.632541, 1.290430),
        (0.05, 100.000000, 29.519905, 0.000000),
    ],
)
def test_cost_experiments(c, expected_jobs, expected_week, expected_share):
    # Reference values from the referee calculation integrating m'(h) in levels.
    tech = Technology(4, 1, curvature_share=c)
    low, high = hours_band(BASE, tech)
    assert hours_band(BASE, tech, panels=8192) == pytest.approx((low, high), abs=1e-8)
    # Invert h w^2.5 (1 + w^3)^0.5 = X/N at the inherited workforce.
    left, right = 0, 1
    for _ in range(55):
        h = (left + right) / 2
        w = 1 - c + c * h
        if h * w**2.5 * (1 + w**3) ** 0.5 < 1:
            left = h
        else:
            right = h
    actual = max(low, h)
    n = exp(-tech.workload(log(actual))[0])
    assert (100 * n, 40 * actual, 100 * (1 - n) / (1 - n * actual)) == pytest.approx(
        (expected_jobs, expected_week, expected_share), abs=1e-6
    )


def test_linear_component_changes_no_ai_band_and_preserves_price_neutrality():
    no_ai = Technology(4, inf, curvature_share=0.25)
    band = hours_band(BASE, no_ai)
    assert band == pytest.approx((0.859199194, 1.131288559), abs=1e-8)
    neutral = replace(no_ai, substitution=no_ai.demand_elasticity, ai_price=0.8)
    assert hours_band(BASE, neutral) == pytest.approx(band, abs=1e-10)
    assert hours_band(replace(BASE, firing=0), neutral, hiring=0) == (1.0, 1.0)


def test_low_volatility_boundary_grid():
    regime = replace(REGIMES["FR"][0], volatility=0.01)
    tech = Technology(4, 1)
    band = hours_band(regime, tech)
    assert hours_band(regime, tech, panels=8192) == pytest.approx(band, abs=1e-8)


def test_domain():
    for c in (0, -0.1, 1.1):
        with pytest.raises(ValueError):
            Technology(4, 1, curvature_share=c)
    tech = Technology(4, 1, curvature_share=0.05)
    for invalid in (
        replace(BASE, firing=0.2),  # exceeds the present cost of leaving a position idle
        replace(BASE, firing=-0.01),
        replace(BASE, attrition=-0.01),
        replace(BASE, volatility=0),
        replace(BASE, demand=0.15),
    ):
        with pytest.raises(ValueError):
            hours_band(invalid, tech)
    with pytest.raises(ValueError):
        hours_band(BASE, tech, hiring=-0.1)

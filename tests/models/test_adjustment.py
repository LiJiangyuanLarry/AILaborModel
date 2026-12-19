from dataclasses import replace
from math import exp, inf, log

import pytest
from scipy.integrate import quad

from ai_labor.models.adjustment import adjustment_rates, hours_band
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE, BENCHMARK, REGIMES, Regime


@pytest.mark.parametrize(
    "price,low,high",
    [(inf, 0.9914193235, 1.0786725984), (1, 0.9914270480, 1.0709615494)],
)
def test_narrow_shocks_with_negative_growth(price: float, low: float, high: float) -> None:
    # Independent moment solutions in hours, integrating the marginal profit derivative.
    regime = replace(BASE, demand=-0.1, volatility=0.005)
    assert hours_band(regime, Technology(price)) == pytest.approx((low, high), abs=1e-9)


@pytest.mark.parametrize("sigma", [1.5, 4.0])
def test_marginal_value_at_hiring(sigma: float) -> None:
    # Integrate the original ODE by RK4, independently of the moment quadrature.
    # Benchmark q = 1, p = 2, mu = 0.6. Use log hours as the integration variable.
    low, high = hours_band(BASE, Technology(1, substitution=sigma))

    def rhs(u, value, slope):
        share = 1 / (1 + exp(-(sigma - 1) * u))
        dy = 3.5 + (sigma - 2.5) * share
        m = (exp(2 * u) - 1) / 2
        return dy * slope, dy * (0.17 * value - 0.015 * slope - m) / 0.005

    value, slope = -0.05, 0.0
    step = log(high / low) / 1024
    for i in range(1024):
        u = log(low) + i * step
        a, b = rhs(u, value, slope)
        c, d = rhs(u + step / 2, value + step * a / 2, slope + step * b / 2)
        e, f = rhs(u + step / 2, value + step * c / 2, slope + step * d / 2)
        g, j = rhs(u + step, value + step * e, slope + step * f)
        value += step * (a + 2 * c + 2 * e + g) / 6
        slope += step * (b + 2 * d + 2 * f + j) / 6
    assert abs(value - 0.083) < 1e-8
    assert abs(slope) < 1e-8


@pytest.mark.parametrize("regime", [BASE, REGIMES["FR"][0], REGIMES["UK"][1]])
@pytest.mark.parametrize("sigma", [1.5, 4.0])
def test_boundary_precision(regime: Regime, sigma: float) -> None:
    tech = Technology(0.8, substitution=sigma)
    coarse = hours_band(regime, tech)
    fine = hours_band(regime, tech, panels=8192)
    assert coarse == pytest.approx(fine, abs=1e-8)


@pytest.mark.parametrize("power,c", [(2, 1), (2, 0.1), (4, 1 / 3), (1.5, 0.75)])
def test_endpoint_elasticities(power: float, c: float) -> None:
    def endpoints(tau):
        tech = Technology(exp(tau), substitution=4, power=power, curvature_share=c)
        f, h = hours_band(BASE, tech)
        return tech.workload(log(f))[0], tech.workload(log(h))[0], f, h

    step = 1e-4
    f0, h0, low, high = endpoints(-step)
    f1, h1, upper_low, upper_high = endpoints(step)
    assert low > upper_low and high < upper_high
    tech = Technology(1, substitution=4, power=power, curvature_share=c)
    _, _, f, h = endpoints(0)

    def shift(hours):
        odds = tech.marginal_cost(hours) ** 3
        return 1.5 * odds / (1 + odds)

    assert shift(f) < (f0 - f1) / (2 * step) < (h0 - h1) / (2 * step) < shift(h)


@pytest.mark.parametrize("drift", [-0.02, 0.0, 0.015])
def test_adjustment_rates_after_initial_jump(drift: float) -> None:
    regime = replace(BASE, attrition=0, demand=drift + BASE.volatility**2 / 2)
    previous = (float("inf"), float("inf"))
    for q in (float("inf"), 1.5, 1.0, 0.8):
        tech = Technology(q, substitution=4)
        firing, hiring = adjustment_rates(regime, tech)
        assert 0 < firing < previous[0] and 0 < hiring < previous[1]
        assert hiring - firing == pytest.approx(drift)
        low, high = hours_band(regime, tech)
        width = tech.workload(log(high))[0] - tech.workload(log(low))[0]
        if drift == 0:
            assert firing == pytest.approx(regime.volatility**2 / (2 * width))
        else:
            assert log(hiring / firing) == pytest.approx(2 * drift * width / regime.volatility**2)
        previous = firing, hiring


def test_benchmark_turnover() -> None:
    for q, dismissal in ((float("inf"), 0.008445), (1, 0.007409)):
        firing, hiring = adjustment_rates(BASE, Technology(q, substitution=4))
        assert firing == pytest.approx(dismissal, abs=5e-7)
        assert hiring - firing == pytest.approx(0.015)
    with pytest.raises(ValueError, match="band width"):
        adjustment_rates(replace(BASE, firing=0), Technology(1, substitution=4), hiring=0)


def test_linear_component_changes_no_ai_band_and_preserves_price_neutrality() -> None:
    no_ai = Technology(inf, substitution=4, curvature_share=0.25)
    band = hours_band(BASE, no_ai)
    assert band == pytest.approx((0.859199194, 1.131288559), abs=1e-8)
    neutral = replace(no_ai, substitution=no_ai.demand_elasticity, ai_price=0.8)
    assert hours_band(BASE, neutral) == pytest.approx(band, abs=1e-10)
    assert hours_band(replace(BASE, firing=0), neutral, hiring=0) == (1.0, 1.0)


def test_low_volatility_boundary_grid() -> None:
    regime = replace(REGIMES["FR"][0], volatility=0.01)
    tech = Technology(1, substitution=4)
    band = hours_band(regime, tech)
    assert hours_band(regime, tech, panels=8192) == pytest.approx(band, abs=1e-8)


@pytest.mark.parametrize(
    "power,share,sigma,volatility",
    [(10, 0.02, 1.5, 0.8), (1.1, 0.7, 1.1, 0.005)],
)
def test_extreme_hours_bands(power: float, share: float, sigma: float, volatility: float) -> None:
    regime = replace(BASE, volatility=volatility)
    tech = Technology(1, power=power, curvature_share=share, substitution=sigma)
    band = hours_band(regime, tech)
    assert hours_band(regime, tech, panels=8192) == pytest.approx(band, abs=1e-9)
    low, high = map(log, band)
    discount = BENCHMARK.rate + regime.attrition
    fire_gap = -discount * regime.firing - tech.marginal_profit(low)
    hire_gap = tech.marginal_profit(high) - discount * BENCHMARK.hiring
    assert fire_gap > 0 and hire_gap > 0

    # Check the integrated-by-parts moments with independent adaptive quadrature.
    def check_moment(root: float) -> None:
        anchor = tech.workload(low if root > 0 else high)[0]

        def weight(u: float) -> float:
            return exp(-root * (tech.workload(u)[0] - anchor))

        def integrand(u: float) -> float:
            return weight(u) * tech.fixed_cost * power * exp(power * u)

        integral, _ = quad(integrand, low, high, epsabs=1e-13, epsrel=1e-13)
        boundary_terms = weight(low) * fire_gap + weight(high) * hire_gap
        assert integral == pytest.approx(boundary_terms, abs=1e-11)

    for root in regime.workload_roots(BENCHMARK.rate):
        check_moment(root)


def test_domain() -> None:
    for c in (0, -0.1, 1.1):
        with pytest.raises(ValueError):
            Technology(1, substitution=4, curvature_share=c)
    tech = Technology(1, substitution=4, curvature_share=0.05)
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

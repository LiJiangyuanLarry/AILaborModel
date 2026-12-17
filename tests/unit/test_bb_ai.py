"""Numerical checks for the permanent-price experiments in the draft."""

import csv
from dataclasses import replace
from math import exp, isclose, isinf, log
from pathlib import Path

import pytest

from src.research import bb_ai, paper_ai
from src.research.bb import REGIMES
from src.research.bb_ai import Technology, hours_band
from src.research.paper_ai import BASE, hours_saved, impact


def test_paper_experiments(tmp_path):
    output = tmp_path / "data/results/bb_ai.csv"
    bb_ai.main(output)
    with output.open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 54
    for row in rows:
        sigma, q = float(row["substitution"]), float(row["ai_price"])
        n, h = float(row["jobs"]), float(row["weekly_hours"]) / 40
        labor, services = float(row["total_hours"]), float(row["ai_services"])
        rho = 1 - 1 / sigma
        quantity = (labor**rho + services**rho) ** (1 / rho)
        price = (1 + q ** (1 - sigma)) ** (1 / (1 - sigma))
        assert abs(float(row["target_jobs"]) - price ** (sigma - 2.5)) < 1e-9
        assert abs(n * h - labor) < 2e-9
        assert isclose(quantity, float(row["output"]), rel_tol=1e-8)
        # At X = 1, differentiate revenue G^mu / mu at the reported input levels.
        assert abs(quantity ** (0.6 - rho) * labor ** (rho - 1) - h) < 1e-8
        if isinf(q):
            assert services == 0
        else:
            assert abs(quantity ** (0.6 - rho) * services ** (rho - 1) - q) < 1e-8
        low, high = float(row["fire_weekly_hours"]), float(row["hire_weekly_hours"])
        assert low <= float(row["weekly_hours"]) <= high
        if n != 1:
            assert float(row["weekly_hours"]) == (low if n < 1 else high)
        if sigma == 2.5 or isinf(q):
            assert (n, h) == (1, 1)

    paper_ai.main(tmp_path)
    root = Path(__file__).resolve().parents[2]
    for name in (
        "data/results/bb_ai.csv",
        "paper/tables/adoption.tex",
        "paper/tables/regimes.tex",
        "paper/tables/savings.tex",
        "paper/tables/sensitivity.tex",
        "paper/tables/costs.tex",
        "paper/tables/retention.tex",
        "paper/tables/matched.tex",
        "paper/tables/floor.tex",
        "paper/tables/nonces.tex",
        "paper/tables/initial.tex",
        "paper/tables/joint.tex",
        "paper/figures/demand.dat",
        "paper/figures/thresholds.tex",
        "paper/figures/price.dat",
        "paper/figures/firing.dat",
    ):
        assert (tmp_path / name).read_text() == (root / name).read_text()


@pytest.mark.parametrize("sigma", [1.5, 4.0])
def test_marginal_value_at_hiring(sigma):
    # Integrate the original ODE by RK4, independently of the moment quadrature.
    # Benchmark q = 1, p = 2, mu = 0.6. Use log hours as the integration variable.
    low, high = hours_band(BASE, Technology(sigma, 1))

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
def test_boundary_precision(regime, sigma):
    tech = Technology(sigma, 0.8)
    coarse = hours_band(regime, tech)
    fine = hours_band(regime, tech, panels=8192)
    assert coarse == pytest.approx(fine, abs=1e-8)


def test_reversal_and_demand_counterfactual():
    # Match the hours firms would schedule if they kept every employee.
    demand_floor, _ = hours_band(BASE, Technology(4, float("inf")))
    previous_jobs, previous_hours = 100, 0
    for q in (1.25, 1.0, 0.8):
        _, jobs, hours, fixed, _ = impact(BASE, q)
        demand_hours = max(40 * demand_floor, fixed)
        demand_jobs = 100 * (fixed / demand_hours) ** 3.5
        assert jobs < demand_jobs
        assert hours > demand_hours
        assert jobs < previous_jobs and hours > previous_hours
        previous_jobs, previous_hours = jobs, hours
    _, jobs, hours, fixed, _ = impact(BASE, 1.5)
    assert jobs == pytest.approx(100)
    assert hours == fixed


def test_saved_hours_beyond_the_firing_threshold():
    previous_saved, previous_shorter = 0, float("inf")
    for q in (1.25, 1.1773439, 1.0, 0.8):
        lost, shorter = hours_saved(q)
        _, jobs, hours, _, _ = impact(BASE, q)
        assert lost + shorter == pytest.approx(4000 - jobs * hours)
        assert lost + shorter > previous_saved
        assert 0 < shorter < previous_shorter
        previous_saved, previous_shorter = lost + shorter, shorter
    assert hours_saved(1.5)[0] == pytest.approx(0)
    lost, shorter = hours_saved(1.1773439)
    assert lost / (lost + shorter) == pytest.approx(0.5, abs=1e-6)


@pytest.mark.parametrize("power,c", [(2, 1), (2, 0.1), (4, 1 / 3), (1.5, 0.75)])
def test_endpoint_elasticities(power, c):
    def endpoints(tau):
        tech = Technology(4, exp(tau), power, curvature_share=c)
        f, h = hours_band(BASE, tech)
        return tech.workload(log(f))[0], tech.workload(log(h))[0], f, h

    step = 1e-4
    f0, h0, low, high = endpoints(-step)
    f1, h1, upper_low, upper_high = endpoints(step)
    assert low > upper_low and high < upper_high
    tech = Technology(4, 1, power, curvature_share=c)
    _, _, f, h = endpoints(0)

    def shift(hours):
        odds = tech.marginal_cost(hours) ** 3
        return 1.5 * odds / (1 + odds)

    assert shift(f) < (f0 - f1) / (2 * step) < (h0 - h1) / (2 * step) < shift(h)


def test_unusually_short_initial_week():
    q, gain, jobs, hours, shorter = paper_ai.initial_conditions(38)
    assert (q, gain, jobs, hours, shorter) == pytest.approx(
        (5.238, 0.709, 71.931, 38.180, -12.982), abs=0.00051
    )
    assert jobs * hours < 3800


def test_common_productivity_offsets_replacement():
    outcomes = [impact(BASE, 1, state=1.5 * log(d)) for d in (1, 1.15, 1.3, 1.5)]
    assert outcomes[0][1] < 100 < outcomes[3][1]
    assert outcomes[1][1] == outcomes[2][1] == 100
    assert outcomes[1][2] < 40 < outcomes[2][2]


def test_waiting_cost_increases_but_is_bounded():
    cases = [paper_ai.initial_costs(q) for q in (1.50, 1.25, 1, 0.8, 0.1)]
    assert cases[0] == (0, 0, 0)
    assert all(equal > operating > waiting > 0 for equal, operating, waiting in cases[1:])
    assert cases[2] == pytest.approx((0.01502065, 0.00846361, 0.007280), abs=5e-7)
    costs = [waiting for _, _, waiting in cases]
    assert costs[0] == 0
    assert all(x < y for x, y in zip(costs, costs[1:]))
    assert costs[-1] < 0.5 - 0.17 * BASE.firing


@pytest.mark.parametrize("drift", [-0.02, 0.0, 0.015])
def test_adjustment_rates_after_initial_jump(drift):
    regime = replace(BASE, attrition=0, demand=drift + BASE.volatility**2 / 2)
    previous = (float("inf"), float("inf"))
    for q in (float("inf"), 1.5, 1.0, 0.8):
        tech = Technology(4, q)
        firing, hiring = bb_ai.adjustment_rates(regime, tech)
        assert 0 < firing < previous[0] and 0 < hiring < previous[1]
        assert hiring - firing == pytest.approx(drift)
        low, high = hours_band(regime, tech)
        width = tech.workload(log(high))[0] - tech.workload(log(low))[0]
        if drift == 0:
            assert firing == pytest.approx(regime.volatility**2 / (2 * width))
        else:
            assert log(hiring / firing) == pytest.approx(2 * drift * width / regime.volatility**2)
        previous = firing, hiring


def test_benchmark_turnover():
    for q, dismissal in ((float("inf"), 0.008445), (1, 0.007409)):
        firing, hiring = bb_ai.adjustment_rates(BASE, Technology(4, q))
        assert firing == pytest.approx(dismissal, abs=5e-7)
        assert hiring - firing == pytest.approx(0.015)
    with pytest.raises(ValueError, match="band width"):
        bb_ai.adjustment_rates(replace(BASE, firing=0), Technology(4, 1), hiring=0)


@pytest.mark.parametrize("p,c,sigma", [(2, 1, 4), (2, 0.25, 4), (4, 1 / 3, 4), (1.5, 0.75, 6)])
def test_matched_comparison(p, c, sigma):
    for price in (1.5, 1.25, 1, 0.8):
        shared, nd, na, hd, ha, gd, ga, old = paper_ai.matched_outcomes(
            price, power=p, curvature_share=c, sigma=sigma, panels=512
        )
        assert nd + 1e-9 >= old >= na - 1e-9
        if na < 100:
            assert nd > na and hd < ha and nd * hd > na * ha and gd < ga
        else:
            assert (nd, hd, ha, gd, ga) == pytest.approx((100, shared, shared, 0, 0))


def test_matched_38_hour_week_and_alternative_target():
    opening = paper_ai.matched_outcomes(paper_ai.price_for_week(38))
    assert opening == pytest.approx((38, 100, 98.81786, 38, 38.11446, 0, 0.04598, 100), abs=1e-5)
    shared, nd, na, _, _, gd, ga, old = paper_ai.matched_outcomes(1)
    assert (shared, nd - old, old - na, gd, ga) == pytest.approx(
        (36.83452, 1.81498, 2.07302, 0.54859, 0.72801), abs=1e-5
    )
    target = impact(BASE, 1)[0]
    alternative = impact(BASE, float("inf"), state=log(target / 100))
    assert alternative[0] == pytest.approx(target)
    assert alternative[1] < na < nd

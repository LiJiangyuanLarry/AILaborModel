"""Finite-horizon headcount restrictions with the benchmark cost function."""

from math import inf

import pytest

from ai_labor.models.retention import retention_bounds, retention_costs


@pytest.mark.parametrize(
    "price, years, wait, fixed",
    [
        (1.50, 0.25, 0.000008297170, 0.000595563729),
        (1.50, 1.00, 0.000259661051, 0.002477525083),
        (1.25, 0.25, 0.000214396623, 0.000880137815),
        (1.25, 1.00, 0.001269028455, 0.003923696906),
        (1.00, 0.25, 0.001776498687, 0.002470112319),
        (1.00, 1.00, 0.006651928435, 0.009708983090),
        (0.80, 0.25, 0.004910341264, 0.005623736770),
        (0.80, 1.00, 0.018224029233, 0.021585855868),
    ],
)
def test_policy_losses(price: float, years: float, wait: float, fixed: float) -> None:
    # Reference values integrate the discounted Gaussian CDF analytically in time.
    estimate = retention_costs(price, years)
    refined = retention_costs(price, years, panels=512)
    assert refined == pytest.approx((wait, fixed), abs=1e-10)
    assert estimate == pytest.approx(refined, abs=2e-10)


def test_short_horizon_rate_in_firing_region() -> None:
    # At q=1, D=-F. Compare with the flow-profit difference less the saving
    # from deferring dismissals, then add the price of replacing departures.
    horizon = 1e-6
    wait, fixed = retention_costs(1.0, horizon)
    expected = 0.00846361493141834 - (0.15 + 0.02) * 0.05 * (1 - 0.860766417862)
    assert wait / horizon == pytest.approx(expected, abs=1e-9)
    assert (fixed - wait) / horizon == pytest.approx(0.02 * (0.083 + 0.05), abs=1e-9)


def test_no_initial_adjustment_and_validation() -> None:
    assert retention_costs(1.5, 0) == (0, 0)
    wait, fixed = retention_costs(1.5, 1e-6)
    assert wait == pytest.approx(0, abs=1e-12)
    assert fixed > 0
    with pytest.raises(ValueError):
        retention_costs(1.0, -1)
    with pytest.raises(ValueError):
        retention_costs(1.0, 1, panels=5)


@pytest.mark.parametrize(
    "price, years, wait_low, fixed_low",
    [
        (inf, 0.25, 0.000000001221, 0.000279663363),
        (inf, 1.00, 0.000008755138, 0.001033681973),
        (1.50, 0.25, 0.000008297170, 0.000595563634),
        (1.50, 1.00, 0.000259308484, 0.002475527070),
        (1.25, 0.25, 0.000214396623, 0.000880137815),
        (1.25, 1.00, 0.001269016318, 0.003923588494),
        (1.00, 0.25, 0.001776498687, 0.002470112319),
        (1.00, 1.00, 0.006651928431, 0.009708982928),
        (0.80, 0.25, 0.004910341264, 0.005623736770),
        (0.80, 1.00, 0.018224029231, 0.021585855866),
    ],
)
def test_expansion_bounds(price: float, years: float, wait_low: float, fixed_low: float) -> None:
    # Independent expansion integrals use log hours and a closed-form time integral.
    wait, fixed = retention_bounds(price, years, panels=512)
    coarse_wait, coarse_fixed = retention_bounds(price, years)
    assert wait + fixed == pytest.approx(coarse_wait + coarse_fixed, abs=2e-10)
    assert (wait[0], fixed[0]) == pytest.approx((wait_low, fixed_low), abs=1e-10)
    assert 0 <= wait[0] == wait[1]
    assert 0 <= fixed[0] <= fixed[1]
    pause, exact_fixed = retention_costs(price, years)
    assert coarse_wait[1] <= pause and coarse_fixed[1] <= exact_fixed
    if price == inf and years == 1:
        assert fixed[1] == pytest.approx(0.001117713538, abs=1e-10)


@pytest.mark.parametrize(
    "years, wait_change, fixed_change",
    [
        (0.25, (0.00177649747,) * 2, (0.00218836204, 0.00219044896)),
        (1.00, (0.00664317329,) * 2, (0.00859126939, 0.00867530112)),
    ],
)
def test_change_relative_to_same_floor_without_ai(
    years: float, wait_change: float, fixed_change: float
) -> None:
    wait, fixed = retention_bounds(1.0, years, incremental=True)
    assert wait == pytest.approx(wait_change, abs=2e-10)
    assert fixed == pytest.approx(fixed_change, abs=2e-10)
    assert retention_bounds(inf, years, incremental=True) == ((0, 0), (0, 0))
    assert retention_bounds(1, 0, incremental=True) == ((0, 0), (0, 0))


def test_price_and_term_ordering_with_expansion() -> None:
    for price in (1.5, 1.25, 1, 0.8):
        short = retention_bounds(price, 0.25, incremental=True)
        long = retention_bounds(price, 1, incremental=True)
        for earlier, later in zip(short, long, strict=True):
            assert 0 < earlier[1] < later[0]
        assert long[0][1] < long[1][0]

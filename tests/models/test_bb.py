from dataclasses import replace

import pytest

from ai_labor.models.bb import employment
from ai_labor.parameters import BASE, REGIMES


def test_frictionless_band_collapses() -> None:
    target = 0.6**2.5
    assert employment(replace(BASE, firing=0), hiring=0) == pytest.approx((target, target, target))


def test_stationary_mean_under_large_negative_drift() -> None:
    # The log MRPL density is concentrated near the firing boundary.
    regime = replace(BASE, demand=-0.1, volatility=0.005)
    hire, fire, mean = employment(regime)
    assert hire < mean < fire
    slope = regime.demand + regime.attrition - regime.volatility**2 / 2
    # The density at the other end is less than 1e-680 times the peak.
    assert mean / fire == pytest.approx(1 / (1 - regime.volatility**2 / (2 * slope)), abs=1e-12)


def test_stationary_mean_is_inside_the_band() -> None:
    for periods in REGIMES.values():
        for regime in periods:
            hire, fire, mean = employment(regime)
            assert 0 < hire < mean < fire
    assert employment(REGIMES["FR"][0])[0] == pytest.approx(0.261286032, abs=1e-9)

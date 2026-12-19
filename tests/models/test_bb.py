from dataclasses import replace

import pytest

from ai_labor.models.bb import employment
from ai_labor.parameters import BASE, REGIMES


def test_frictionless_band_collapses() -> None:
    target = 0.6**2.5
    assert employment(replace(BASE, firing=0), hiring=0) == pytest.approx((target, target, target))


def test_stationary_mean_is_inside_the_band() -> None:
    for periods in REGIMES.values():
        for regime in periods:
            hire, fire, mean = employment(regime)
            assert 0 < hire < mean < fire
    assert employment(REGIMES["FR"][0])[0] == pytest.approx(0.261286032, abs=1e-9)

import pytest

from ai_labor.models.contracts import compare_contracts, value_contract
from ai_labor.parameters import REGIMES


def test_hourly_optimum_beats_full_attendance() -> None:
    regime = REGIMES["FR"][0]
    hourly, flexible = compare_contracts(regime, 0.2, 0.8)
    assert hourly.min_attendance == pytest.approx(0.975660864, abs=1e-8)
    assert hourly.cost <= value_contract(regime, 0.0, 1.0, 1.0).cost
    assert hourly.cost - flexible.cost == pytest.approx(0.034914814, abs=1e-8)
    assert flexible.min_attendance == 0

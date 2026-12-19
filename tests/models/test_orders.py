from dataclasses import replace

import pytest

from ai_labor.models.orders import firing_boundary
from ai_labor.parameters import BASE, REGIMES


def test_guarantee_controls_firing() -> None:
    assert firing_boundary(BASE, 0) == 0
    assert firing_boundary(replace(BASE, firing=0), 0.8, hiring=0) == 0.8
    assert firing_boundary(REGIMES["UK"][1], 1) == pytest.approx(0.921722, abs=1e-6)
    assert firing_boundary(BASE, 0.8) < firing_boundary(BASE, 1)

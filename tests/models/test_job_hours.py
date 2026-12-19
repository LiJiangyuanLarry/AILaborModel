from dataclasses import replace

import pytest

from ai_labor.models.job_hours import employment_band
from ai_labor.parameters import BASE


def test_quadratic_cost_job_band() -> None:
    assert employment_band(BASE, 2) == pytest.approx((0.854221833, 1.200575152), abs=1e-9)
    assert employment_band(replace(BASE, firing=0), 2, hiring=0) == pytest.approx((1, 1))
    with pytest.raises(ValueError):
        employment_band(BASE, 1)

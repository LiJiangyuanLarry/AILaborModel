from math import exp, log

import pytest

from ai_labor.experiments.adoption import impact
from ai_labor.experiments.sensitivity import initial_conditions, productivity_cases
from ai_labor.models.adjustment import hours_band
from ai_labor.models.technology import Technology
from ai_labor.parameters import BASE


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
def test_cost_experiments(
    c: float, expected_jobs: float, expected_week: float, expected_share: float
) -> None:
    # Reference values from the referee calculation integrating m'(h) in levels.
    tech = Technology(1, substitution=4, curvature_share=c)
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
    actual = max(low, (left + right) / 2)
    n = exp(-tech.workload(log(actual))[0])
    assert (100 * n, 40 * actual, 100 * (1 - n) / (1 - n * actual)) == pytest.approx(
        (expected_jobs, expected_week, expected_share), abs=1e-6
    )


def test_unusually_short_initial_week() -> None:
    q, gain, jobs, hours, shorter = initial_conditions(38)
    assert (q, gain, jobs, hours, shorter) == pytest.approx(
        (5.238, 0.709, 71.931, 38.180, -12.982), abs=0.00051
    )
    assert jobs * hours < 3800


def test_joint_output_includes_productivity() -> None:
    for factor, outcome in productivity_cases():
        labor = outcome.total_hours / 100
        services = outcome.ai_services / 100
        bundle = (labor**0.75 + services**0.75) ** (1 / 0.75)
        assert outcome.output == pytest.approx(100 * factor * bundle, abs=1e-10)


def test_common_productivity_offsets_replacement() -> None:
    outcomes = [impact(BASE, 1, state=1.5 * log(d)) for d in (1, 1.15, 1.3, 1.5)]
    assert outcomes[0].jobs < 100 < outcomes[3].jobs
    assert outcomes[1].jobs == outcomes[2].jobs == 100
    assert outcomes[1].weekly_hours < 40 < outcomes[2].weekly_hours

from math import exp, log, sumprod

import pytest

from ai_labor.experiments.adoption import displacement, solution
from ai_labor.models.adjustment import hours_band
from ai_labor.models.technology import Technology
from ai_labor.numerics import simpson_weights
from ai_labor.paper.figures import Curves, figures, paper_style
from ai_labor.paper.tables import TableData
from ai_labor.parameters import BASE, BENCHMARK, WEEK


def test_grids_and_crossings(paper_data: tuple[TableData, Curves]) -> None:
    _, curves = paper_data
    assert len(curves.prices) == len(curves.demand) == 125
    assert len(curves.firing) == 122
    firing = {point.x: point.outcome for point in curves.firing}
    assert list(firing) == sorted(firing)
    (threshold,) = firing.keys() - {i / 400 for i in range(121)}
    assert threshold == pytest.approx(0.2045656204, abs=1e-9)
    kink = firing[threshold]
    assert kink.jobs == pytest.approx(100, abs=1e-8)
    assert kink.firing_hours == pytest.approx(kink.retained_hours, abs=1e-9)
    assert curves.demand[0].demand_jobs == pytest.approx(78.260057685, abs=1e-9)
    assert curves.firing[0].outcome.jobs == pytest.approx(81.328674650, abs=1e-9)
    assert curves.firing[-1].outcome.jobs == 100
    by_price = {p.x: p.outcome for p in curves.prices}
    assert by_price[curves.thresholds.equal].job_share == pytest.approx(50, abs=1e-6)
    assert by_price[curves.thresholds.firing].jobs == pytest.approx(100, abs=1e-6)
    assert by_price[0.8].shorter == pytest.approx(3.129407090, abs=1e-9)
    for ai, demand in zip(curves.prices, curves.demand, strict=True):
        assert ai.outcome.retained_hours == demand.retained_hours
        assert ai.outcome.weekly_hours == demand.ai_hours


@pytest.mark.parametrize("price", [0.8, 1.0, 1.25])
def test_displacement_weights(price: float) -> None:
    profile = displacement(price)
    panels = len(profile.hours) - 1
    dx = (profile.hours[-1] - profile.hours[0]) / panels
    weights = simpson_weights(panels)
    assert profile.firing[-1] == profile.hiring[0] == 0
    assert profile.local[0] < profile.xi_f < profile.xi_h < profile.local[-1]

    def boundaries(q: float) -> list[float]:
        tech = Technology(q)
        return [tech.workload(log(h))[0] for h in hours_band(BASE, tech)]

    step = 1e-4
    low, high = boundaries(price * exp(-step)), boundaries(price * exp(step))
    for j, density in enumerate((profile.firing, profile.hiring)):
        assert min(density) >= 0
        assert sumprod(weights, density) * dx / 3 == pytest.approx(1.0, abs=1e-12)
        weighted = [d * a for d, a in zip(density, profile.local, strict=True)]
        response = sumprod(weights, weighted) * dx / 3
        assert response == pytest.approx((profile.xi_f, profile.xi_h)[j], abs=1e-12)
        assert response == pytest.approx((low[j] - high[j]) / (2 * step), abs=1e-7)


def test_solution() -> None:
    data = solution()
    f, h = data.workload.index(data.firing), data.workload.index(data.hiring)
    assert 0 < f < h < len(data.workload) - 1
    assert data.value[: f + 1] == pytest.approx([-BASE.firing] * (f + 1))
    assert data.value[h:] == pytest.approx([BENCHMARK.hiring] * (len(data.workload) - h))
    assert data.value[f : h + 1] == sorted(data.value[f : h + 1])
    low, high = hours_band(BASE, Technology(1.0))
    assert data.weekly_hours[: f + 1] == pytest.approx([WEEK * low] * (f + 1))
    assert data.weekly_hours[h:] == pytest.approx([WEEK * high] * (len(data.workload) - h))
    assert data.weekly_hours[f : h + 1] == pytest.approx(data.retained_hours[f : h + 1])
    assert data.retained_hours[0] < WEEK * low < WEEK < WEEK * high < data.retained_hours[-1]


def test_axes_and_annotations(paper_data: tuple[TableData, Curves]) -> None:
    with paper_style():
        charts = dict(figures(paper_data[1]))
    assert len(charts["savings"].axes[0].collections) == 2
    labels = [t.get_text() for t in charts["savings"].axes[0].texts]
    assert "1.289" in labels[0] and "1.177" in labels[1]
    for name, figure in charts.items():
        assert len(figure.axes) == (1 if name == "savings" else 2)
        descending = name in {"demand", "price", "savings"}
        assert all(ax.xaxis_inverted() == descending for ax in figure.axes)

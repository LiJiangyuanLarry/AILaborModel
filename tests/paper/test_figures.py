import pytest

from ai_labor.paper.figures import Curves, figures, paper_style
from ai_labor.paper.tables import TableData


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


def test_axes_and_annotations(paper_data: tuple[TableData, Curves]) -> None:
    with paper_style():
        charts = dict(figures(paper_data[1]))
    assert len(charts["savings"].axes[0].collections) == 2
    labels = [t.get_text() for t in charts["savings"].axes[0].texts]
    assert "1.289" in labels[0] and "1.177" in labels[1]
    for name, figure in charts.items():
        assert len(figure.axes) == (1 if name == "savings" else 2)
        assert all(ax.xaxis_inverted() == (name != "firing") for ax in figure.axes)

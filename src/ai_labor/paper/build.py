"""Compute each paper experiment once and publish its final manuscript inputs."""

from pathlib import Path

from ai_labor.experiments import adoption, comparisons, sensitivity
from ai_labor.experiments.commitments import policy_comparison
from ai_labor.parameters import BENCHMARK

from .figures import Curves, figures, paper_style
from .tables import TableData, render_tables


def collect() -> tuple[TableData, Curves]:
    commitments, floors = policy_comparison()
    tables = TableData(
        parameters=BENCHMARK,
        adoption=adoption.adoption_grid((BENCHMARK.substitution,)),
        matched=comparisons.matched_cases(),
        commitments=commitments,
        floors=floors,
        costs=sensitivity.cost_cases(),
        initial=sensitivity.starting_weeks(),
        nonces=sensitivity.variable_elasticity_cases(),
        sensitivity=sensitivity.variations(),
        joint=sensitivity.productivity_cases(),
    )
    thresholds = adoption.thresholds()
    extra = (comparisons.price_for_week(comparisons.demand_floor()), comparisons.price_for_week(38))
    prices = adoption.price_curve(thresholds, extra)
    curves = Curves(
        prices,
        comparisons.demand_curve(prices),
        adoption.firing_curve(),
        thresholds,
        adoption.displacement(),
    )
    return tables, curves


def build(paper: Path) -> None:
    """Write all LaTeX row fragments and PDF figures inside a manuscript directory."""
    data, curves = collect()
    tables = paper / "tables"
    plots = paper / "figures"
    tables.mkdir(parents=True, exist_ok=True)
    plots.mkdir(parents=True, exist_ok=True)
    for name, rows in render_tables(data).items():
        (tables / f"{name}.tex").write_text(rows, encoding="utf-8", newline="\n")
    with paper_style():
        for name, fig in figures(curves):
            fig.savefig(plots / f"{name}.pdf", metadata={"CreationDate": None})

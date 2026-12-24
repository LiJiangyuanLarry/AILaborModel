from dataclasses import replace

import pytest

from ai_labor.paper.figures import Curves
from ai_labor.paper.tables import TableData, render_tables


def test_parameter_rows_follow_calibration(paper_data: tuple[TableData, Curves]) -> None:
    data, _ = paper_data
    params = render_tables(data)["parameters"]
    assert params.count(" & ") == 20
    assert r"\(H\) & 0.083 &" in params
    assert r"\(\sigma\) & 4.00 &" in params
    modified = replace(data, parameters=replace(data.parameters, hiring=0.123))
    assert r"\(H\) & 0.123 &" in render_tables(modified)["parameters"]


@pytest.mark.parametrize(
    "name,nrows,ncols,anchor",
    [
        ("matched", 5, 6, "0.8000 & 35.396 & 78.260 & 71.148 & 37.964 & 38.241"),
        ("matched_delay", 5, 4, "1.2567 & 38.000 & 0.000 & 0.046"),
        ("savings", 5, 5, "1.00 & 17.84 & 13.92 & 3.92 & 78.05"),
        ("adoption", 6, 6, "1.00 & 70.71 & 86.08 & 38.18 & 82.16 & 189.24"),
        ("retention", 4, 8, "0.80 & 5.0452 & 2.2600 & 2.0148"),
        ("floor", 5, 9, "No AI & 0.1034 & 0.1118 & 0.0000"),
        ("costs", 7, 7, "4 & 0.33 & 25.00 & 36.62 & 86.15"),
        ("initial", 5, 6, "38 & 5.238 & 0.709 & 71.931 & 38.180"),
        ("nonces", 7, 8, "0.02 & 0.20 & 1.01973 & 1.01961"),
        ("sensitivity", 7, 8, "0.05 & 2.00 & 6.00 & 76.16 & 38.38"),
        ("joint", 6, 5, "1.50 & 129.90 & 109.35 & 41.65 & 113.84"),
        ("regimes", 3, 7, "United Kingdom II & 0.25 & 12.70 & 11.60"),
    ],
)
def test_table_cells(
    paper_data: tuple[TableData, Curves], name: str, nrows: int, ncols: int, anchor: str
) -> None:
    rows = render_tables(paper_data[0])[name].splitlines()
    assert len(rows) == nrows
    assert all(row.endswith(r"\\") and len(row.split(" & ")) == ncols for row in rows)
    assert any(row.startswith(anchor) for row in rows)

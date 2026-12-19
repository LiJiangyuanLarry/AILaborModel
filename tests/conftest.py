"""Keep the numerical paper results in memory for the rendering tests."""

import pytest

from ai_labor.paper.build import collect
from ai_labor.paper.figures import Curves
from ai_labor.paper.tables import TableData


@pytest.fixture(scope="session")
def paper_data() -> tuple[TableData, Curves]:
    return collect()

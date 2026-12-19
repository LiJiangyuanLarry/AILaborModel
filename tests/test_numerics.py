from math import sqrt

import pytest

from ai_labor.numerics import bisect, simpson_weights


def test_bracket() -> None:
    assert bisect(lambda x: x * x < 2, 0, 2) == pytest.approx(sqrt(2), abs=1e-14)


@pytest.mark.parametrize("panels", [2, 10, 512])
def test_simpson_integrates_cubic_exactly(panels: int) -> None:
    weights = simpson_weights(panels)
    assert len(weights) == panels + 1
    total = sum(w * (i / panels) ** 3 for i, w in enumerate(weights))
    assert total / (3 * panels) == pytest.approx(0.25, abs=1e-14)


@pytest.mark.parametrize("panels", [0, 1, 3])
def test_invalid_grid(panels: int) -> None:
    with pytest.raises(ValueError):
        simpson_weights(panels)

"""Numerical routines shared by the model and experiment modules."""

from collections.abc import Callable
from functools import lru_cache


def bisect(below: Callable[[float], bool], left: float, right: float, steps: int = 60) -> float:
    """Last midpoint for a bracket where below switches from true to false."""
    if steps < 1:
        raise ValueError("Bisection requires at least one step")
    middle = left
    for _ in range(steps):
        middle = (left + right) / 2
        if below(middle):
            left = middle
        else:
            right = middle
    return middle


@lru_cache(maxsize=16)
def simpson_weights(panels: int) -> tuple[int, ...]:
    """Unscaled composite Simpson weights. Multiply by the grid spacing divided by three."""
    if not isinstance(panels, int) or panels < 2 or panels % 2:
        raise ValueError("Simpson quadrature needs an even number of panels")
    return (1,) + (4, 2) * (panels // 2 - 1) + (4, 1)

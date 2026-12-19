"""Employment adjustment with stochastic orders and guaranteed paid hours."""

from math import exp, log

from ai_labor.numerics import bisect
from ai_labor.parameters import BENCHMARK, Regime


def firing_boundary(
    p: Regime,
    guarantee: float,
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
    *,
    floor_pay: float | None = None,
    base_pay: float = 0.0,
) -> float:
    """Marginal payroll is floor_pay below guarantee and base_pay above it."""
    if floor_pay is None:
        floor_pay = base_pay + guarantee
    growth = p.demand - p.productivity
    if not 0 <= guarantee <= 1 or min(hiring, p.firing, p.attrition, base_pay) < 0:
        raise ValueError("Invalid hours guarantee or adjustment parameters")
    if floor_pay < base_pay:
        raise ValueError("The pay floor must cover the base pay")
    if rate <= max(growth, 0) or p.volatility <= 0:
        raise ValueError("Require positive volatility and discount above zero and workload growth")

    discount = rate + p.attrition
    if guarantee == 0:
        floor_pay = base_pay
    if floor_pay <= discount * p.firing:
        return 0.0
    if p.firing == hiring == 0:
        return 1.0 if base_pay else guarantee

    positive, negative = p.workload_roots(rate)

    def fundamental(distance: float) -> float:
        # G(exp(distance)) solves the homogeneous marginal cost equation.
        return (positive * exp(negative * distance) - negative * exp(positive * distance)) / (
            positive - negative
        )

    # Solve D(1) = -hiring for the log distance from firing to hiring.
    # When firing occurs above the kink, only the base component is relevant.
    left = 0.0
    target = float("inf")
    if base_pay > discount * p.firing:
        target = (discount * hiring + base_pay) / (base_pay - discount * p.firing)
    if guarantee > 0 and target > fundamental(-log(guarantee)):
        left = -log(guarantee)
        target = (discount * hiring + base_pay + (floor_pay - base_pay) * fundamental(left)) / (
            floor_pay - discount * p.firing
        )
    right = left + 1 / positive
    while fundamental(right) < target:
        right += 1 / positive
    return exp(-bisect(lambda distance: fundamental(distance) < target, left, right))

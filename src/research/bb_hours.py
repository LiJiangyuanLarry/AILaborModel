"""Employment adjustment with stochastic orders and guaranteed paid hours."""

import csv
from math import exp, log, sqrt
from pathlib import Path

from src.research.bb import REGIMES, Regime


def workload_roots(p: Regime, rate: float) -> tuple[float, float]:
    """Characteristic roots for workload per incumbent between adjustments."""
    variance = p.volatility**2
    slope = p.demand - p.productivity + p.attrition - variance / 2
    discount = rate + p.attrition
    root = sqrt(slope**2 + 2 * variance * discount)
    return (root - slope) / variance, -(root + slope) / variance


def firing_boundary(
    p: Regime,
    guarantee: float,
    rate=0.15,
    hiring=0.083,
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

    positive, negative = workload_roots(p, rate)

    def fundamental(distance):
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
    for _ in range(60):
        middle = (left + right) / 2
        if fundamental(middle) < target:
            left = middle
        else:
            right = middle
    return exp(-middle)


def main(output: Path, productivity_factor: float):
    """Start at full utilization and hold current orders fixed during an upward shock."""
    if productivity_factor < 1:
        raise ValueError("This experiment requires a nonnegative productivity shock")
    workload = 1 / productivity_factor
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "country",
                "regime",
                "productivity_factor",
                "guarantee",
                "firing_boundary",
                "jobs_ratio",
                "productive_hours_ratio",
                "paid_hours_ratio",
                "payroll_ratio",
            ]
        )
        for country, regimes in REGIMES.items():
            for index, regime in enumerate(regimes, start=1):
                for guarantee in (0, 0.8, 0.9, 0.95, 1):
                    boundary = firing_boundary(regime, guarantee)
                    hours = max(workload, boundary)
                    jobs = workload / hours
                    paid = max(hours, guarantee)
                    writer.writerow(
                        [
                            country,
                            index,
                            productivity_factor,
                            guarantee,
                            f"{boundary:.8f}",
                            f"{jobs:.8f}",
                            f"{hours:.8f}",
                            f"{paid:.8f}",
                            f"{jobs * paid:.8f}",
                        ]
                    )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2] / "data/results/bb_hours.csv", 1.25)

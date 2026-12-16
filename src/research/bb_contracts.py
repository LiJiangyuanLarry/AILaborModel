"""Endogenous attendance and pay contracts in the stochastic-orders model."""

import csv
from dataclasses import dataclass
from pathlib import Path

from src.research.bb import REGIMES, Regime
from src.research.bb_hours import firing_boundary, workload_roots

RATE = 0.15


@dataclass(frozen=True)
class Contract:
    kind: str
    base_pay: float
    hourly_rate: float
    min_attendance: float
    boundary: float
    cost: float


def payroll_value(
    p: Regime,
    base_pay: float,
    hourly_rate: float,
    wage_kink: float,
    rate=RATE,
    hiring=0.083,
) -> tuple[float, float]:
    """Boundary and PV at full utilization for pay base_pay + rate * max(x, wage_kink)."""
    if min(base_pay, hourly_rate) < 0 or not 0 <= wage_kink <= 1:
        raise ValueError("Invalid pay or wage kink")
    floor_pay = base_pay + hourly_rate * wage_kink
    boundary = firing_boundary(p, wage_kink, rate, hiring, floor_pay=floor_pay, base_pay=base_pay)
    growth = p.demand - p.productivity
    discount = rate + p.attrition
    _, negative = workload_roots(p, rate)
    exponent = -negative
    # Only integrate the extra marginal cost where the wage floor actually binds.
    adjustment = (
        base_pay
        + (floor_pay - base_pay) * max(wage_kink, boundary) ** exponent
        - (floor_pay - discount * p.firing) * boundary**exponent
    ) / exponent
    cost = (
        base_pay + hourly_rate + (growth + p.attrition + discount / exponent) * hiring + adjustment
    ) / (rate - growth)
    return boundary, cost


def value_contract(
    p: Regime,
    base_pay: float,
    hourly_rate: float,
    min_attendance: float,
    rate=RATE,
    hiring=0.083,
) -> Contract:
    """PV per initial full-time worker, starting at full utilization. Excludes setup cost."""
    if base_pay and min_attendance:
        raise ValueError("Two-part contracts schedule only productive hours")
    boundary, cost = payroll_value(p, base_pay, hourly_rate, min_attendance, rate, hiring)
    return Contract(
        "two_part" if base_pay else "hourly",
        base_pay,
        hourly_rate,
        min_attendance,
        boundary,
        cost,
    )


def compare_contracts(p: Regime, fixed_need: float, time_cost: float) -> tuple[Contract, Contract]:
    """Optimize a common hourly rate and compare it with the participation-cost schedule."""
    if fixed_need <= 0 or time_cost < 0:
        raise ValueError("Require a positive fixed need and nonnegative time cost")

    def hourly(b):
        return value_contract(p, 0.0, time_cost + fixed_need / b, b)

    flexible = value_contract(p, fixed_need, time_cost, 0.0)
    # Any hourly contract costs at least w times the PV of required hours.
    # The feasible b=1 contract therefore bounds the search away from zero.
    full = hourly(1.0)
    growth = p.demand - p.productivity
    lower = min(1.0, fixed_need / ((RATE - growth) * full.cost - time_cost))
    steps = 256
    grid = [lower + (1 - lower) * i / steps for i in range(steps)] + [1.0]
    costs = [hourly(b).cost for b in grid]
    best = min(range(len(grid)), key=costs.__getitem__)
    left = grid[max(0, best - 1)]
    right = grid[min(steps, best + 1)]
    for _ in range(45):
        third = (right - left) / 3
        if hourly(left + third).cost < hourly(right - third).cost:
            right -= third
        else:
            left += third
    optimal = min(full, hourly(grid[best]), hourly((left + right) / 2), key=lambda item: item.cost)
    return optimal, flexible


def main(output: Path, productivity_factor: float):
    """Unexpected productivity jump after signing. All monetary units use initial full-time pay."""
    if productivity_factor < 1:
        raise ValueError("The experiment requires a nonnegative productivity shock")
    workload = 1 / productivity_factor
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "country",
                "regime",
                "fixed_need",
                "time_cost",
                "productivity_factor",
                "contract",
                "base_pay",
                "hourly_rate",
                "min_attendance",
                "pv_cost",
                "break_even_setup",
                "firing_boundary",
                "jobs_ratio",
                "productive_hours",
                "attendance",
                "pay_ratio",
                "payroll_ratio",
            ]
        )
        for country, regimes in REGIMES.items():
            for index, regime in enumerate(regimes, start=1):
                for need in (0.2, 0.4, 0.6, 0.8):
                    hourly, flexible = compare_contracts(regime, need, 1 - need)
                    for contract in (hourly, flexible):
                        hours = max(workload, contract.boundary)
                        jobs = workload / hours
                        attendance = max(hours, contract.min_attendance)
                        pay = contract.base_pay + contract.hourly_rate * attendance
                        pay_ratio = pay / (contract.base_pay + contract.hourly_rate)
                        values = [
                            contract.base_pay,
                            contract.hourly_rate,
                            contract.min_attendance,
                            contract.cost,
                            hourly.cost - flexible.cost,
                            contract.boundary,
                            jobs,
                            hours,
                            attendance,
                            pay_ratio,
                            jobs * pay_ratio,
                        ]
                        writer.writerow(
                            [
                                country,
                                index,
                                need,
                                round(1 - need, 2),
                                productivity_factor,
                                contract.kind,
                                *(f"{value:.9f}" for value in values),
                            ]
                        )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2] / "data/results/bb_contracts.csv", 1.25)

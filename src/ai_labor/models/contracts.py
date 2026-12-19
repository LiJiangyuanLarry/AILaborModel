"""Endogenous attendance and pay contracts in the stochastic-orders model."""

from dataclasses import dataclass

from ai_labor.parameters import BENCHMARK, Regime

from .orders import firing_boundary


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
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
) -> tuple[float, float]:
    """Boundary and PV at full utilization for pay base_pay + rate * max(x, wage_kink)."""
    if min(base_pay, hourly_rate) < 0 or not 0 <= wage_kink <= 1:
        raise ValueError("Invalid pay or wage kink")
    floor_pay = base_pay + hourly_rate * wage_kink
    boundary = firing_boundary(p, wage_kink, rate, hiring, floor_pay=floor_pay, base_pay=base_pay)
    growth = p.demand - p.productivity
    discount = rate + p.attrition
    _, negative = p.workload_roots(rate)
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
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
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

    def hourly(b: float) -> Contract:
        return value_contract(p, 0.0, time_cost + fixed_need / b, b)

    flexible = value_contract(p, fixed_need, time_cost, 0.0)
    # Any hourly contract costs at least w times the PV of required hours.
    # The feasible b=1 contract therefore bounds the search away from zero.
    full = hourly(1.0)
    growth = p.demand - p.productivity
    lower = min(1.0, fixed_need / ((BENCHMARK.rate - growth) * full.cost - time_cost))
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

"""Replications of BB and the earlier order, contract and job-hours experiments."""

from collections.abc import Iterator
from dataclasses import dataclass, fields, replace

from ai_labor.models.bb import employment
from ai_labor.models.contracts import compare_contracts, payroll_value
from ai_labor.models.job_hours import employment_band
from ai_labor.models.monitoring import Monitoring, incentive_contract
from ai_labor.models.orders import firing_boundary
from ai_labor.parameters import BASE, BENCHMARK, REGIMES, WEEK, Regime

# Published (LH, LF) pairs in Table 1 parameter order, then All. Preserve printed signs.
TABLE_2 = {
    "FR": [(-0.2, -10.4), (-2.1, 0.1), (0.8, -14.7), (-0.2, -9.4), (0, 32.1), (-4.3, -17.3)],
    "DE": [(-0.2, -5.8), (0.3, 0), (1, -19.2), (-0.2, -4.4), (0, 35.3), (0.8, -10.9)],
    "IT": [(-0.4, -11), (-2.8, 0.1), (1, -26.8), (-0.3, 9), (0, 43.7), (-6.8, -27.8)],
    "UK": [(-0.1, -2.1), (-1, 0.1), (1.5, -12.4), (0, 0.5), (0, 11.5), (-0.2, -6.5)],
}
MEANS = {"FR": 1.8, "DE": 1.7, "IT": 4.0, "UK": 2.2}


@dataclass(frozen=True)
class Replication:
    country: str
    change: str
    measure: str
    base: float
    new: float
    pct: float
    bb_pct: float
    gap_pp: float


def replicate_bb() -> list[Replication]:
    """Recompute Table 2 changes and the stationary means in percentage points."""
    rows: list[Replication] = []
    for country, (first, second) in REGIMES.items():
        base = employment(first)
        cases = {
            f.name: replace(first, **{f.name: getattr(second, f.name)}) for f in fields(Regime)
        }
        cases["all"] = second
        for (name, case), pair in zip(cases.items(), TABLE_2[country], strict=True):
            published = (*pair, MEANS[country]) if name == "all" else pair
            new = employment(case)
            for i, reference in enumerate(published):
                pct = 100 * (new[i] / base[i] - 1)
                rows.append(
                    Replication(
                        country,
                        name,
                        ("LH", "LF", "mean")[i],
                        base[i],
                        new[i],
                        pct,
                        reference,
                        pct - reference,
                    )
                )
    return rows


def _regimes() -> Iterator[tuple[str, int, Regime]]:
    for country, regimes in REGIMES.items():
        for index, regime in enumerate(regimes, start=1):
            yield country, index, regime


def _workload(productivity_factor: float) -> float:
    if productivity_factor < 1:
        raise ValueError("These experiments require a nonnegative productivity shock")
    return 1 / productivity_factor


@dataclass(frozen=True)
class OrderShock:
    country: str
    regime: int
    productivity_factor: float
    guarantee: float
    firing_boundary: float
    jobs_ratio: float
    productive_hours_ratio: float
    paid_hours_ratio: float
    payroll_ratio: float


def order_shocks(productivity_factor: float = 1.25) -> list[OrderShock]:
    """Start at full utilization and hold orders fixed across guarantees."""
    workload = _workload(productivity_factor)
    rows: list[OrderShock] = []
    for country, index, regime in _regimes():
        for guarantee in (0, 0.8, 0.9, 0.95, 1):
            boundary = firing_boundary(regime, guarantee)
            hours = max(workload, boundary)
            jobs = workload / hours
            paid = max(hours, guarantee)
            rows.append(
                OrderShock(
                    country,
                    index,
                    productivity_factor,
                    guarantee,
                    boundary,
                    jobs,
                    hours,
                    paid,
                    jobs * paid,
                )
            )
    return rows


@dataclass(frozen=True)
class ContractShock:
    country: str
    regime: int
    fixed_need: float
    time_cost: float
    productivity_factor: float
    contract: str
    base_pay: float
    hourly_rate: float
    min_attendance: float
    pv_cost: float
    break_even_setup: float
    firing_boundary: float
    jobs_ratio: float
    productive_hours: float
    attendance: float
    pay_ratio: float
    payroll_ratio: float


def contract_shocks(productivity_factor: float = 1.25) -> list[ContractShock]:
    """Compare contracts signed before the unexpected productivity jump."""
    workload = _workload(productivity_factor)
    rows: list[ContractShock] = []
    for country, index, regime in _regimes():
        for need in (0.2, 0.4, 0.6, 0.8):
            hourly, flexible = compare_contracts(regime, need, 1 - need)
            for contract in (hourly, flexible):
                hours = max(workload, contract.boundary)
                jobs = workload / hours
                attendance = max(hours, contract.min_attendance)
                pay = contract.base_pay + contract.hourly_rate * attendance
                pay_ratio = pay / (contract.base_pay + contract.hourly_rate)
                rows.append(
                    ContractShock(
                        country,
                        index,
                        need,
                        1 - need,
                        productivity_factor,
                        contract.kind,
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
                    )
                )
    return rows


@dataclass(frozen=True)
class MonitoringShock:
    country: str
    regime: int
    audit: str
    productivity_factor: float
    remote: float
    onsite: float
    wage_kink: float
    min_attendance: float
    firing_boundary: float
    jobs_ratio: float
    productive_hours: float
    attendance: float
    pay: float
    worker_rent: float
    ic_slack: float
    pv_cost: float
    saving_vs_onsite: float


def monitoring_shocks(productivity_factor: float = 1.25) -> list[MonitoringShock]:
    """Compare verification mechanisms at the same order and effort requirements."""
    workload = _workload(productivity_factor)
    fixed_need, time_cost, effort = 0.3, 0.6, 0.1
    onsite = Monitoring("onsite", 0, 0.11)
    reference = incentive_contract(onsite, fixed_need, time_cost, effort)
    audits = [
        onsite,
        Monitoring("asynchronous_matched_pay", onsite.detection(reference.wage_kink), 0),
        Monitoring("asynchronous_full_day", onsite.detection(1), 0),
        Monitoring("weak_onsite", 0, 0.08),
        Monitoring("perfect", 1, 0),
    ]
    contracts = [(a, incentive_contract(a, fixed_need, time_cost, effort)) for a in audits]
    rows: list[MonitoringShock] = []
    for country, index, regime in _regimes():
        _, onsite_cost = payroll_value(
            regime, reference.base_pay, reference.hourly_rate, reference.wage_kink
        )
        for audit, contract in contracts:
            boundary, cost = payroll_value(
                regime, contract.base_pay, contract.hourly_rate, contract.wage_kink
            )
            hours = max(workload, boundary)
            attendance = max(hours, contract.min_attendance)
            pay = contract.base_pay + contract.hourly_rate * max(hours, contract.wage_kink)
            rent = pay - fixed_need - time_cost * attendance - effort
            slack = audit.detection(attendance) * pay - effort
            rows.append(
                MonitoringShock(
                    country,
                    index,
                    audit.name,
                    productivity_factor,
                    audit.remote,
                    audit.onsite,
                    contract.wage_kink,
                    contract.min_attendance,
                    boundary,
                    workload / hours,
                    hours,
                    attendance,
                    pay,
                    rent,
                    slack,
                    cost,
                    onsite_cost - cost,
                )
            )
    return rows


@dataclass(frozen=True)
class JobShock:
    case: str
    power: float
    demand_ratio: float
    productivity_ratio: float
    hire_n_over_target: float
    fire_n_over_target: float
    fire_weekly_hours: float
    hire_weekly_hours: float
    target_ratio: float
    jobs_ratio: float
    weekly_hours: float
    total_hours_ratio: float


def job_shocks(mu: float = BENCHMARK.mu) -> list[JobShock]:
    """Change demand or productivity from the same frictionless allocation."""
    cases = {
        "illustration": BASE,
        "higher_firing_cost": replace(BASE, firing=0.20),
        "FR_1": REGIMES["FR"][0],
        "UK_2": REGIMES["UK"][1],
    }
    shocks = [(z, 1.0) for z in (1.0, 0.9, 0.8, 0.7)] + [(1.0, 1.25)]
    rows: list[JobShock] = []
    for name, regime in cases.items():
        for power in (2, 4, 8):
            lower, upper = employment_band(regime, power, mu)
            elasticity = (1 - mu) / (power - mu)
            if not lower <= 1 <= upper:
                raise ValueError("The initial allocation would already require adjustment")
            for demand, productivity in shocks:
                target = demand * productivity ** (mu / (1 - mu))
                jobs = min(upper * target, max(1.0, lower * target))
                hours = (target / jobs) ** elasticity
                rows.append(
                    JobShock(
                        name,
                        power,
                        demand,
                        productivity,
                        lower,
                        upper,
                        WEEK * upper ** (-elasticity),
                        WEEK * lower ** (-elasticity),
                        target,
                        jobs,
                        WEEK * hours,
                        jobs * hours,
                    )
                )
    return rows

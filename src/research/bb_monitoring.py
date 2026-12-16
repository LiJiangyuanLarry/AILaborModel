"""Hidden quality effort, verification timing and employment under stochastic orders."""

import csv
from dataclasses import dataclass
from pathlib import Path

from src.research.bb import REGIMES
from src.research.bb_contracts import payroll_value


@dataclass(frozen=True)
class Monitoring:
    name: str
    remote: float
    onsite: float

    def detection(self, attendance: float) -> float:
        """Detection probability conditional on skipping the quality task."""
        return self.remote + self.onsite * attendance


@dataclass(frozen=True)
class IncentiveContract:
    base_pay: float
    hourly_rate: float
    wage_kink: float
    min_attendance: float


def incentive_contract(
    audit: Monitoring, fixed_need: float, time_cost: float, effort: float
) -> IncentiveContract:
    """Cheapest high-effort contract with nonnegative pay and no false detections."""
    if fixed_need < 0 or time_cost <= 0 or effort <= 0:
        raise ValueError("Require nonnegative fixed need and positive time and effort costs")
    if min(audit.remote, audit.onsite) < 0 or audit.detection(1) > 1:
        raise ValueError("Invalid detection probabilities")
    if audit.detection(1) == 0:
        raise ValueError("High effort cannot be implemented with no informative signal")

    base = fixed_need + effort
    if audit.detection(0) * base >= effort:
        return IncentiveContract(base, time_cost, 0.0, 0.0)
    if audit.detection(1) * (base + time_cost) <= effort:
        # Incentives bind even at full attendance.
        attendance = 1.0 if audit.onsite > 0 else 0.0
        return IncentiveContract(effort / audit.detection(1), 0.0, 0.0, attendance)

    # Participation pay rises with attendance and incentive pay weakly falls.
    left, right = 0.0, 1.0
    for _ in range(60):
        middle = (left + right) / 2
        if audit.detection(middle) * (base + time_cost * middle) < effort:
            left = middle
        else:
            right = middle
    # With asynchronous verification, release the worker when production ends.
    return IncentiveContract(base, time_cost, right, right if audit.onsite > 0 else 0.0)


def main(output: Path, productivity_factor: float):
    if productivity_factor < 1:
        raise ValueError("The experiment requires a nonnegative productivity shock")
    fixed_need, time_cost, effort = 0.3, 0.6, 0.1
    workload = 1 / productivity_factor
    onsite = Monitoring("onsite", 0, 0.11)
    kink = incentive_contract(onsite, fixed_need, time_cost, effort).wage_kink
    audits = [
        onsite,
        Monitoring("asynchronous_matched_pay", onsite.detection(kink), 0),
        Monitoring("asynchronous_full_day", onsite.detection(1), 0),
        Monitoring("weak_onsite", 0, 0.08),
        Monitoring("perfect", 1, 0),
    ]
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "country",
                "regime",
                "audit",
                "productivity_factor",
                "remote",
                "onsite",
                "wage_kink",
                "min_attendance",
                "firing_boundary",
                "jobs_ratio",
                "productive_hours",
                "attendance",
                "pay",
                "worker_rent",
                "ic_slack",
                "pv_cost",
                "saving_vs_onsite",
            ]
        )
        for country, regimes in REGIMES.items():
            for index, regime in enumerate(regimes, start=1):
                reference = incentive_contract(onsite, fixed_need, time_cost, effort)
                _, onsite_cost = payroll_value(
                    regime, reference.base_pay, reference.hourly_rate, reference.wage_kink
                )
                for audit in audits:
                    contract = incentive_contract(audit, fixed_need, time_cost, effort)
                    boundary, cost = payroll_value(
                        regime, contract.base_pay, contract.hourly_rate, contract.wage_kink
                    )
                    hours = max(workload, boundary)
                    attendance = max(hours, contract.min_attendance)
                    pay = contract.base_pay + contract.hourly_rate * max(hours, contract.wage_kink)
                    rent = pay - fixed_need - time_cost * attendance - effort
                    slack = audit.detection(attendance) * pay - effort
                    values = [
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
                    ]
                    writer.writerow(
                        [
                            country,
                            index,
                            audit.name,
                            *(f"{value:z.9f}" for value in values),
                        ]
                    )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2] / "data/results/bb_monitoring.csv", 1.25)

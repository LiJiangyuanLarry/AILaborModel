"""Hidden quality effort, verification timing and employment under stochastic orders."""

from dataclasses import dataclass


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

"""Economic quantities shared by the experiments. All employment indices start at 100."""

from dataclasses import dataclass

from ai_labor.parameters import WEEK, Regime


@dataclass(frozen=True)
class Impact:
    """Schedules in hours/week, quantities and employment indexed to the initial allocation."""

    target_jobs: float
    jobs: float
    weekly_hours: float
    retained_hours: float
    firing_hours: float
    hiring_hours: float
    ai_services: float
    output: float

    @property
    def total_hours(self) -> float:
        return self.jobs * self.weekly_hours / WEEK

    @property
    def lost(self) -> float:
        """Percentage points of initial hours saved by reducing headcount."""
        return 100 - self.jobs

    @property
    def shorter(self) -> float:
        """Percentage points saved by shorter weeks for the retained workforce."""
        return self.jobs * (WEEK - self.weekly_hours) / WEEK

    @property
    def saved(self) -> float:
        return self.lost + self.shorter

    @property
    def job_share(self) -> float:
        """Percentage contribution of headcount when total hours change."""
        return 100 * self.lost / self.saved


@dataclass(frozen=True)
class Adoption:
    case: str
    regime: Regime
    substitution: float
    price: float
    outcome: Impact


@dataclass(frozen=True)
class Thresholds:
    firing: float
    equal: float


@dataclass(frozen=True)
class CurvePoint:
    x: float
    outcome: Impact

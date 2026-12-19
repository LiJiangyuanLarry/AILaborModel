"""Calibrations in annual rates and years of standard labor cost."""

from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Regime:
    demand: float
    volatility: float
    attrition: float
    productivity: float
    firing: float

    def workload_roots(self, rate: float) -> tuple[float, float]:
        """Characteristic roots for workload per incumbent between adjustments."""
        variance = self.volatility**2
        slope = self.demand - self.productivity + self.attrition - variance / 2
        discount = rate + self.attrition
        root = sqrt(slope**2 + 2 * variance * discount)
        return (root - slope) / variance, -(root + slope) / variance


@dataclass(frozen=True)
class Benchmark:
    """Parameters shared by the paper's solvers, experiments and calibration table."""

    regime: Regime = Regime(demand=0, volatility=0.10, attrition=0.02, productivity=0, firing=0.05)
    mu: float = 0.6
    rate: float = 0.15
    hiring: float = 0.083
    substitution: float = 4.0
    power: float = 2.0
    curvature_share: float = 1.0
    weekly_hours: float = 40.0


BENCHMARK = Benchmark()
BASE = BENCHMARK.regime
WEEK = BENCHMARK.weekly_hours

# Bentolila and Bertola (1990), Table 1. Each pair is ordered by period.
REGIMES = {
    "FR": (Regime(0.055, 0.065, 0.127, 0.049, 0.687), Regime(0.007, 0.124, 0.079, 0.020, 0.916)),
    "DE": (Regime(0.048, 0.114, 0.220, 0.046, 0.562), Regime(0.014, 0.105, 0.141, 0.029, 0.750)),
    "IT": (Regime(0.062, 0.100, 0.147, 0.051, 0.812), Regime(0.012, 0.162, 0.065, 0.024, 1.083)),
    "UK": (Regime(0.029, 0.086, 0.227, 0.034, 0.187), Regime(0.010, 0.116, 0.127, 0.037, 0.250)),
}

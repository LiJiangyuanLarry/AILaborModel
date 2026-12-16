"""Optimal headcount and hours under BB's original isoelastic product demand."""

import csv
from dataclasses import replace
from pathlib import Path

from src.research.bb import REGIMES, Regime, employment


def employment_band(
    regime: Regime, curvature: float, mu=0.6, rate=0.15, hiring=0.083
) -> tuple[float, float]:
    """Return hiring and firing levels relative to frictionless headcount."""
    if not 0 < mu < 1 or curvature <= 1:
        raise ValueError("Require 0 < mu < 1 and a cost power above one")
    growth = regime.demand + mu / (1 - mu) * regime.productivity
    if growth >= rate:
        raise ValueError("Discounting must dominate frictionless employment growth")
    fixed_cost = 1 - 1 / curvature
    reduced_mu = mu * (curvature - 1) / (curvature - mu)
    # Divide reduced profits and both adjustment costs by the fixed cost per worker.
    reduced = replace(regime, demand=growth, productivity=0.0, firing=regime.firing / fixed_cost)
    if (rate + regime.attrition) * reduced.firing >= 1:
        raise ValueError("This experiment requires a finite firing boundary")
    lower, upper, _ = employment(reduced, reduced_mu, rate, hiring / fixed_cost)
    frictionless = reduced_mu ** (1 / (1 - reduced_mu))
    return lower / frictionless, upper / frictionless


def main(output: Path, mu=0.6):
    """Compare level shocks from the same initial frictionless allocation."""
    example = Regime(demand=0, volatility=0.10, attrition=0.02, productivity=0, firing=0.05)
    cases = {
        "illustration": example,
        "higher_firing_cost": replace(example, firing=0.20),
        "FR_1": REGIMES["FR"][0],
        "UK_2": REGIMES["UK"][1],
    }
    shocks = [(z, 1.0) for z in (1.0, 0.9, 0.8, 0.7)] + [(1.0, 1.25)]
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "case",
                "power",
                "demand_ratio",
                "productivity_ratio",
                "hire_N_over_target",
                "fire_N_over_target",
                "fire_weekly_hours",
                "hire_weekly_hours",
                "target_ratio",
                "jobs_ratio",
                "weekly_hours",
                "total_hours_ratio",
            ]
        )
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
                    values = [
                        lower,
                        upper,
                        40 * upper ** (-elasticity),
                        40 * lower ** (-elasticity),
                        target,
                        jobs,
                        40 * hours,
                        jobs * hours,
                    ]
                    writer.writerow(
                        [name, power, demand, productivity, *(f"{value:.9f}" for value in values)]
                    )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2] / "data/results/bb_job_hours.csv")

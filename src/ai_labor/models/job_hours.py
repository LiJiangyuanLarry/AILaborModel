"""Optimal headcount and hours under BB's original isoelastic product demand."""

from dataclasses import replace

from ai_labor.parameters import BENCHMARK, Regime

from .bb import employment


def employment_band(
    regime: Regime,
    curvature: float,
    mu: float = BENCHMARK.mu,
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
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

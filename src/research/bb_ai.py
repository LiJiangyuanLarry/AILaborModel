"""AI services and labor as CES inputs under BB demand and costly job adjustment."""

import csv
from dataclasses import dataclass
from math import exp, expm1, log, log1p
from pathlib import Path

from src.research.bb import REGIMES, Regime
from src.research.bb_hours import workload_roots
from src.research.bb_job_hours import employment_band


@dataclass(frozen=True)
class Technology:
    substitution: float
    ai_price: float
    power: float = 2.0
    mu: float = 0.6

    def __post_init__(self):
        if self.substitution <= 1 or self.ai_price <= 0 or self.power <= 1 or not 0 < self.mu < 1:
            raise ValueError("Require substitution and power > 1, positive price and 0 < mu < 1")

    @property
    def demand_elasticity(self):
        return 1 / (1 - self.mu)

    def workload(self, log_hours):
        """Log X/N and its derivative with respect to log hours, after optimal AI purchases."""
        sigma = self.substitution
        epsilon = self.demand_elasticity
        log_wage = (self.power - 1) * log_hours
        odds = exp((sigma - 1) * (log_wage - log(self.ai_price)))
        log_price = log_wage - log1p(odds) / (sigma - 1)
        y = log_hours + sigma * log_wage + (epsilon - sigma) * log_price
        slope = 1 + (self.power - 1) * (epsilon + sigma * odds) / (1 + odds)
        return y, slope

    def marginal_profit(self, log_hours):
        return (1 - 1 / self.power) * expm1(self.power * log_hours)


def hours_band(
    regime: Regime, tech: Technology, rate=0.15, hiring=0.083, panels=4096
) -> tuple[float, float]:
    """Solve the two smooth-pasting equations in log hours by Newton iteration."""
    if panels < 2 or panels % 2:
        raise ValueError("Simpson quadrature needs an even number of panels")
    hire_n, fire_n = employment_band(regime, tech.power, tech.mu, rate, hiring)
    if hiring == regime.firing == 0:
        return 1.0, 1.0
    # Start from the analytical no-AI solution.
    elasticity = (1 - tech.mu) / (tech.power - tech.mu)
    low, high = -elasticity * log(fire_n), -elasticity * log(hire_n)
    if tech.ai_price == float("inf") or tech.substitution == tech.demand_elasticity:
        return exp(low), exp(high)
    growth = regime.demand + (tech.demand_elasticity - 1) * regime.productivity
    state = Regime(growth, regime.volatility, regime.attrition, 0, regime.firing)
    roots = workload_roots(state, rate)
    discount = rate + regime.attrition

    def equation(root, left, right):
        # Scale exponentials at the dominant endpoint. Jacobian uses unscaled
        # endpoint derivatives with the same row scaling as the residual.
        y_low, slope_low = tech.workload(left)
        y_high, slope_high = tech.workload(right)
        anchor = y_low if root > 0 else y_high
        weight_low = exp(-root * (y_low - anchor))
        weight_high = exp(-root * (y_high - anchor))
        step = (right - left) / panels
        total = 0.0
        for i in range(panels + 1):
            point = left + i * step
            y, slope = tech.workload(point)
            weight = 1 if i in (0, panels) else 2 + 2 * (i % 2)
            total += weight * exp(-root * (y - anchor)) * tech.marginal_profit(point) * slope
        residual = root * step * total / 3 + discount * (
            regime.firing * weight_low + hiring * weight_high
        )
        d_low = (
            -root * weight_low * slope_low * (tech.marginal_profit(left) + discount * regime.firing)
        )
        d_high = root * weight_high * slope_high * (tech.marginal_profit(right) - discount * hiring)
        return residual, d_low, d_high

    for _ in range(30):
        first, a, b = equation(roots[0], low, high)
        second, c, d = equation(roots[1], low, high)
        if max(abs(first), abs(second)) < 1e-11 and low < high:
            return exp(low), exp(high)
        determinant = a * d - b * c
        low += (b * second - d * first) / determinant
        high += (c * first - a * second) / determinant
    raise ArithmeticError("The hours boundaries did not converge")


def main(output: Path):
    """Permanent access to AI from a no-AI initial state with X = N = h = 1."""
    cases = {
        "illustration": Regime(0, 0.10, 0.02, 0, 0.05),
        "FR_1": REGIMES["FR"][0],
        "UK_2": REGIMES["UK"][1],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "case",
                "substitution",
                "ai_price",
                "target_jobs",
                "fire_weekly_hours",
                "hire_weekly_hours",
                "jobs",
                "weekly_hours",
                "total_hours",
                "ai_services",
                "output",
            ]
        )
        for name, regime in cases.items():
            for sigma in (1.5, 2.5, 4.0):
                for price in (float("inf"), 2.0, 1.5, 1.25, 1.0, 0.8):
                    tech = Technology(sigma, price)
                    low, high = hours_band(regime, tech)
                    # At X/N = 1 solve for desired hours before projecting onto the band.
                    z = 0.0
                    for _ in range(30):
                        y, slope = tech.workload(z)
                        if abs(y) < 1e-12:
                            break
                        z -= y / slope
                    else:
                        raise ArithmeticError("Interior hours did not converge")
                    hours = min(high, max(low, exp(z)))
                    jobs = exp(-tech.workload(log(hours))[0])
                    labor = jobs * hours
                    services = labor * (hours ** (tech.power - 1) / price) ** sigma
                    rho = 1 - 1 / sigma
                    quantity = (labor**rho + services**rho) ** (1 / rho)
                    values = [
                        exp(-tech.workload(0)[0]),
                        40 * low,
                        40 * high,
                        jobs,
                        40 * hours,
                        labor,
                        services,
                        quantity,
                    ]
                    writer.writerow([name, sigma, price, *(f"{value:.9f}" for value in values)])


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2] / "data/results/bb_ai.csv")

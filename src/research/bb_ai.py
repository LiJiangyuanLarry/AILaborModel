"""AI services and labor as CES inputs under BB demand and costly job adjustment."""

import csv
from dataclasses import dataclass, replace
from math import exp, expm1, isfinite, log, log1p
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
    curvature_share: float = 1.0

    def __post_init__(self):
        if not all(isfinite(x) and x > 1 for x in (self.substitution, self.power)):
            raise ValueError("Substitution and power must be finite and greater than one")
        if not (self.ai_price > 0 and 0 < self.mu < 1 and 0 < self.curvature_share <= 1):
            raise ValueError("Require positive price, 0 < mu < 1 and 0 < curvature_share <= 1")

    @property
    def demand_elasticity(self):
        return 1 / (1 - self.mu)

    @property
    def fixed_cost(self):
        return self.curvature_share * (1 - 1 / self.power)

    def cost(self, hours):
        """Flow cost per position, with C(1) = C'(1) = 1."""
        c = self.curvature_share
        return self.fixed_cost + (1 - c) * hours + c * hours**self.power / self.power

    def marginal_cost(self, hours):
        c = self.curvature_share
        return 1 - c + c * hours ** (self.power - 1)

    def workload(self, log_hours):
        """Log X/N and its derivative with respect to log hours, after optimal AI purchases."""
        sigma = self.substitution
        epsilon = self.demand_elasticity
        eta = self.power - 1
        log_wage = eta * log_hours
        if self.curvature_share < 1:
            c = self.curvature_share
            variable = c * exp(log_wage)
            wage = 1 - c + variable
            eta *= variable / wage
            log_wage = log(wage)
        log_q = log(self.ai_price)
        log_odds = (sigma - 1) * (log_wage - log_q)
        # Scale both CES terms by the larger one even at extreme AI prices.
        ratio = exp(-abs(log_odds))
        log_price = min(log_wage, log_q) - log1p(ratio) / (sigma - 1)
        mix = epsilon + sigma * ratio if log_odds <= 0 else sigma + epsilon * ratio
        y = log_hours + sigma * log_wage + (epsilon - sigma) * log_price
        slope = 1 + eta * mix / (1 + ratio)
        return y, slope

    def marginal_profit(self, log_hours):
        return self.fixed_cost * expm1(self.power * log_hours)


def hours_band(
    regime: Regime, tech: Technology, rate=0.15, hiring=0.083, panels=4096
) -> tuple[float, float]:
    """Solve the two smooth-pasting equations in log hours by Newton iteration."""
    if not isinstance(panels, int) or panels < 2 or panels % 2:
        raise ValueError("Simpson quadrature needs an even number of panels")
    growth = regime.demand + (tech.demand_elasticity - 1) * regime.productivity
    costs = (hiring, regime.firing, regime.attrition)
    if not all(isfinite(v) for v in (growth, rate, regime.volatility, *costs)):
        raise ValueError("Regime and adjustment parameters must be finite")
    if regime.volatility <= 0 or rate <= max(growth, 0) or min(costs) < 0:
        raise ValueError("Check volatility, discounting, attrition and adjustment costs")
    discount = rate + regime.attrition
    if discount * regime.firing >= tech.fixed_cost:
        raise ValueError("A finite firing boundary requires (r + attrition) F < C(0)")
    if hiring == regime.firing == 0:
        return 1.0, 1.0
    # Dividing the marginal equation by c scales H and F by 1/c. Use the c=1
    # no-AI solution as a seed only: a linear wage term changes the workload map.
    share = tech.curvature_share
    seed = replace(regime, firing=regime.firing / share)
    hire_n, fire_n = employment_band(seed, tech.power, tech.mu, rate, hiring / share)
    elasticity = (1 - tech.mu) / (tech.power - tech.mu)
    low, high = -elasticity * log(fire_n), -elasticity * log(hire_n)
    if share == 1 and (
        tech.ai_price == float("inf") or tech.substitution == tech.demand_elasticity
    ):
        return exp(low), exp(high)
    state = Regime(growth, regime.volatility, regime.attrition, 0, regime.firing)
    roots = workload_roots(state, rate)

    def equation(root, left, right):
        # Scale exponentials at the dominant endpoint. Jacobian uses unscaled
        # endpoint derivatives with the same row scaling as the residual.
        y_low, slope_low = tech.workload(left)
        y_high, slope_high = tech.workload(right)
        anchor = y_low if root > 0 else y_high
        weight_low = exp(-root * (y_low - anchor))
        weight_high = exp(-root * (y_high - anchor))
        step = (right - left) / panels
        # If a uniform grid has fewer than eight panels per exponential decay
        # length, sample distance from the dominant endpoint as t^3 instead.
        concentrate = abs(root * (y_high - y_low)) > panels / 8
        total = 0.0
        for i in range(panels + 1):
            weight = 1 if i in (0, panels) else 2 + 2 * (i % 2)
            if concentrate:
                t = i / panels
                offset = (right - left) * t**3
                point = left + offset if root > 0 else right - offset
                weight *= 3 * t**2
            else:
                point = left + i * step
            y, slope = tech.workload(point)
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
        if (
            max(abs(first), abs(second)) < 1e-11
            and tech.marginal_profit(low) < -discount * regime.firing
            and tech.marginal_profit(high) > discount * hiring
        ):
            return exp(low), exp(high)
        determinant = a * d - b * c
        low += (b * second - d * first) / determinant
        high += (c * first - a * second) / determinant
    raise ArithmeticError("The hours boundaries did not converge")


def adjustment_rates(
    regime: Regime, tech: Technology, rate=0.15, hiring=0.083, panels=4096
) -> tuple[float, float]:
    """Long-run mean of active firings and hires per current employee per year.

    Each flow is divided by the contemporaneous workforce before time averaging.
    The initial jump and natural departures are excluded.
    """
    low, high = hours_band(regime, tech, rate, hiring, panels)
    width = tech.workload(log(high))[0] - tech.workload(log(low))[0]
    if width <= 0:
        raise ValueError("Proportional adjustment rates require a positive band width")
    variance = regime.volatility**2
    growth = regime.demand + (tech.demand_elasticity - 1) * regime.productivity
    drift = growth + regime.attrition - variance / 2
    if drift == 0:
        return (variance / (2 * width),) * 2
    # The larger flow is stable even for a very large absolute drift.
    exponent = -2 * abs(drift) * width / variance
    larger = -abs(drift) / expm1(exponent)
    smaller = larger * exp(exponent)
    return (smaller, larger) if drift > 0 else (larger, smaller)


def main(output: Path):
    """Permanent access to AI from a no-AI initial state with X = N = h = 1."""
    cases = {
        "illustration": Regime(0, 0.10, 0.02, 0, 0.05),
        "FR_1": REGIMES["FR"][0],
        "UK_2": REGIMES["UK"][1],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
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
                    services = labor * (tech.marginal_cost(hours) / price) ** sigma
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

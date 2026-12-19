"""Labor costs, workload inversion and CES production under BB demand."""

from abc import ABC, abstractmethod
from dataclasses import KW_ONLY, dataclass
from math import exp, expm1, inf, isfinite, log, log1p

from ai_labor.parameters import BENCHMARK


@dataclass(frozen=True)
class LaborTechnology(ABC):
    """Cost schedule and workload map needed by the employment solver."""

    ai_price: float
    _: KW_ONLY
    power: float = BENCHMARK.power
    mu: float = BENCHMARK.mu
    curvature_share: float = BENCHMARK.curvature_share

    def __post_init__(self) -> None:
        if not isfinite(self.power) or self.power <= 1:
            raise ValueError("Power must be finite and greater than one")
        if not (self.ai_price > 0 and 0 < self.mu < 1 and 0 < self.curvature_share <= 1):
            raise ValueError("Require positive price, 0 < mu < 1 and 0 < curvature_share <= 1")

    @property
    def demand_elasticity(self) -> float:
        return 1 / (1 - self.mu)

    @property
    def fixed_cost(self) -> float:
        return self.curvature_share * (1 - 1 / self.power)

    def cost(self, hours: float) -> float:
        """Flow cost per position, with C(1) = C'(1) = 1."""
        c = self.curvature_share
        return self.fixed_cost + (1 - c) * hours + c * hours**self.power / self.power

    def marginal_cost(self, hours: float) -> float:
        c = self.curvature_share
        return 1 - c + c * hours ** (self.power - 1)

    @abstractmethod
    def workload(self, log_hours: float) -> tuple[float, float]:
        """Log X/N and its derivative with respect to log hours."""

    @property
    def has_labor_only_band(self) -> bool:
        """Whether the analytical employment band with no AI applies."""
        return self.curvature_share == 1 and self.ai_price == inf

    def marginal_profit(self, log_hours: float) -> float:
        return self.fixed_cost * expm1(self.power * log_hours)

    def log_hours_at_marginal_profit(self, profit: float) -> float:
        """Invert m = k(exp(p u) - 1) in log hours u."""
        return log1p(profit / self.fixed_cost) / self.power

    def log_hours(self, state: float, *, tolerance: float = 1e-12, steps: int = 30) -> float:
        """Invert the workload map at fixed headcount, with state = log(X/N)."""
        u = 0.0
        for _ in range(steps):
            y, slope = self.workload(u)
            if abs(y - state) < tolerance:
                return u
            u -= (y - state) / slope
        raise ArithmeticError("Interior hours did not converge")


@dataclass(frozen=True, kw_only=True)
class Technology(LaborTechnology):
    """CES technology with a constant elasticity of substitution."""

    substitution: float = BENCHMARK.substitution

    def __post_init__(self) -> None:
        super().__post_init__()
        if not isfinite(self.substitution) or self.substitution <= 1:
            raise ValueError("Substitution must be finite and greater than one")

    @property
    def has_labor_only_band(self) -> bool:
        return super().has_labor_only_band or (
            self.curvature_share == 1 and self.substitution == self.demand_elasticity
        )

    def workload(self, log_hours: float) -> tuple[float, float]:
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

    def production(self, labor: float, hours: float) -> tuple[float, float]:
        """Optimal AI services and CES output at a given total labor and schedule."""
        services = labor * (self.marginal_cost(hours) / self.ai_price) ** self.substitution
        rho = 1 - 1 / self.substitution
        return services, (labor**rho + services**rho) ** (1 / rho)

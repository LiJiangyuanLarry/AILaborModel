"""An input price cut with variable substitution elasticity and product demand elasticity two."""

from dataclasses import dataclass, field
from math import exp, expm1, log, log1p

from ai_labor.numerics import simpson_weights
from ai_labor.parameters import BASE, BENCHMARK, WEEK

from .adjustment import adjust, hours_band
from .technology import LaborTechnology


@dataclass(frozen=True, kw_only=True)
class VariableElasticity(LaborTechnology):
    """Use the same labor costs as the CES model. Local substitution elasticity is 3 + 2z."""

    mu: float = field(default=0.5, init=False)
    power: float = field(default=2.0, init=False)
    curvature_share: float = 0.5

    def state(self, log_hours: float) -> tuple[float, float, float]:
        """Return log X/N, its derivative in log hours and the shift a = -Phi_tau."""
        h = exp(log_hours)
        w = self.marginal_cost(h)
        # z = (1 + 4(w/q)^4)^(-1/2), s = 1 - z. Work in logs at very small q.
        v = log(2) + 2 * (log(w) - log(self.ai_price))
        log_z = -max(v, 0) - 0.5 * log1p(exp(-2 * abs(v)))
        s = -expm1(log_z)
        a = s * (1 + 2 * exp(log_z))
        # P = w sqrt(2z/(1+z)), P_w = z P/w and y = log h + 2 log P - log P_w.
        y = log_hours + 2 * log(w) - 0.5 * (log_z + log1p(-s / 2))
        eta = self.curvature_share * h / w
        return y, 1 + eta * (2 + a), a

    def workload(self, log_hours: float) -> tuple[float, float]:
        return self.state(log_hours)[:2]


@dataclass(frozen=True)
class Outcome:
    y_f: float
    y_h: float
    h_f: float
    h_h: float
    jobs: float
    weekly_hours: float
    xi_f: float
    xi_h: float
    a_f: float
    a_h: float


def counterexample(q: float, *, curvature_share: float = 0.5, panels: int = 512) -> Outcome:
    """Post-adoption outcomes for X = N0 = 1. Boundary schedules are in standard weeks."""
    tech = VariableElasticity(q, curvature_share=curvature_share)
    low, high = hours_band(BASE, tech, panels=panels)
    left, right = log(low), log(high)
    f, _, a_f = tech.state(left)
    t, _, a_h = tech.state(right)
    decision = adjust(tech, (low, high))

    # Integrate each normalized kernel in u = log h. With p = 2, m_y dy = c h^2 du.
    # Constant factors cancel. Rescale the two kernels at their respective endpoints.
    positive, negative = BASE.workload_roots(BENCHMARK.rate)
    gap = positive - negative
    mass_f = mass_h = shift_f = shift_h = 0.0
    for i, w in enumerate(simpson_weights(panels)):
        u = left + (right - left) * i / panels
        y, _, a = tech.state(u)
        weight = w * exp(2 * u)
        k_f = weight * exp(-positive * (y - f)) * -expm1(-gap * (t - y))
        k_h = weight * exp(-negative * (y - t)) * -expm1(-gap * (y - f))
        mass_f += k_f
        mass_h += k_h
        shift_f += k_f * a
        shift_h += k_h * a
    return Outcome(
        f,
        t,
        low,
        high,
        decision.jobs,
        WEEK * decision.hours,
        shift_f / mass_f,
        shift_h / mass_h,
        a_f,
        a_h,
    )

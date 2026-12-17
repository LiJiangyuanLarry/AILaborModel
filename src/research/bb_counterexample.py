"""An input price cut with variable substitution elasticity and product demand elasticity two."""

from dataclasses import dataclass, field
from math import exp, expm1, log, log1p

from src.research.bb_ai import Technology, hours_band
from src.research.bb_hours import workload_roots
from src.research.bb_retention import BASE, HIRE, RATE


@dataclass(frozen=True)
class VariableElasticity(Technology):
    """Use the same labor costs as the CES model. Local substitution elasticity is 3 + 2z."""

    # The inherited solver checks the constant-elasticity shortcut only at c=1.
    # Here the limiting substitution elasticity already exceeds demand elasticity.
    substitution: float = field(default=3.0, init=False)
    mu: float = field(default=0.5, init=False)
    power: float = field(default=2.0, init=False)
    curvature_share: float = 0.5

    def state(self, log_hours):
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

    def workload(self, log_hours):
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


def counterexample(q: float, *, curvature_share=0.5, panels=512) -> Outcome:
    """Post-adoption outcomes for X = N0 = 1. Boundary schedules are in standard weeks."""
    tech = VariableElasticity(q, curvature_share=curvature_share)
    low, high = hours_band(BASE, tech, RATE, HIRE, panels)
    left, right = log(low), log(high)
    f, _, a_f = tech.state(left)
    t, _, a_h = tech.state(right)
    # At standard hours y >= 0, so the initial state never calls for hiring.
    if f > 0:
        jobs, week = exp(-f), 40 * low
    else:
        u = 0.0
        for _ in range(30):
            y, slope = tech.workload(u)
            if abs(y) < 1e-12:
                break
            u -= y / slope
        else:
            raise ArithmeticError("Interior hours did not converge")
        jobs, week = 1.0, 40 * exp(u)

    # Integrate each normalized kernel in u = log h. With p = 2, m_y dy = c h^2 du.
    # Constant factors cancel. Rescale the two kernels at their respective endpoints.
    positive, negative = workload_roots(BASE, RATE)
    gap = positive - negative
    mass_f = mass_h = shift_f = shift_h = 0.0
    for i in range(panels + 1):
        u = left + (right - left) * i / panels
        y, _, a = tech.state(u)
        weight = (1 if i in (0, panels) else 2 + 2 * (i % 2)) * exp(2 * u)
        k_f = weight * exp(-positive * (y - f)) * -expm1(-gap * (t - y))
        k_h = weight * exp(-negative * (y - t)) * -expm1(-gap * (y - f))
        mass_f += k_f
        mass_h += k_h
        shift_f += k_f * a
        shift_h += k_h * a
    return Outcome(f, t, low, high, jobs, week, shift_f / mass_f, shift_h / mass_h, a_f, a_h)

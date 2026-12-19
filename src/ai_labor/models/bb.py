"""Bentolila and Bertola (1990), stationary employment and adjustment boundaries."""

from math import exp, expm1, sqrt

from ai_labor.numerics import bisect
from ai_labor.parameters import BENCHMARK, Regime


def employment(
    p: Regime,
    mu: float = BENCHMARK.mu,
    rate: float = BENCHMARK.rate,
    hiring: float = BENCHMARK.hiring,
) -> tuple[float, float, float]:
    """Return LH, LF and BB's stationary mean at A = Z = w = 1."""
    power = 1 / (1 - mu)
    if hiring == p.firing == 0:
        target = mu**power
        return target, target, target

    discount = rate + p.attrition
    drift = mu * p.productivity + (1 - mu) * (p.demand + p.attrition - mu * p.volatility**2 / 2)
    variance = ((1 - mu) * p.volatility) ** 2
    slope = drift - variance / 2
    root = sqrt(slope**2 + 2 * variance * discount)
    positive = 2 * discount / (root + slope)
    negative = -(root + slope) / variance
    lower_value = 1 / discount - p.firing
    upper_value = 1 / discount + hiring
    if lower_value <= 0:
        raise ValueError("Table 2 solver requires a positive firing threshold")

    def values(width: float) -> tuple[float, float]:
        # Eq. (5) with d=1, u=exp(width). Scale each power at its nearest boundary.
        high = exp((1 - positive) * width)
        low = exp((negative - 1) * width)
        weight = (1 - low) / (1 - high * low)
        bottom = 1 - weight * high / positive - (1 - weight * high) / negative
        top = exp(width) * (1 - weight / positive - (1 - weight) / negative)
        return bottom / (discount - drift), top / (discount - drift)

    # Homogeneity eliminates d from the ratio of (4c') and (4a').
    left, right = 0.0, 1.0
    while values(right)[1] / values(right)[0] < upper_value / lower_value:
        right *= 2

    def below(width: float) -> bool:
        bottom, top = values(width)
        return top * lower_value < bottom * upper_value

    width = bisect(below, left, right)
    bottom, top = values(width)
    d = lower_value / bottom
    u = d * exp(width)
    hiring_limit = (mu / u) ** power
    firing_limit = (mu / d) ** power

    # Integrate eq. (12) from the end with higher density to avoid exponential overflow.
    def integral(exponent: float) -> float:
        return -expm1(-width * exponent) / exponent if exponent else width

    exponent = 2 * slope / variance
    if exponent < 0:
        mean = firing_limit * integral(power - exponent) / integral(-exponent)
    else:
        mean = hiring_limit * integral(exponent - power) / integral(exponent)
    if not hiring_limit <= mean <= firing_limit or abs(d * top - upper_value) > 1e-10:
        raise ArithmeticError("Inconsistent BB solution")
    return hiring_limit, firing_limit, mean

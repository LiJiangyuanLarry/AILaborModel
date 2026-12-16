"""Bentolila and Bertola (1990), Tables 1–2 and the mean changes on p. 397."""

import csv
from dataclasses import dataclass, fields, replace
from math import exp, expm1, sqrt
from pathlib import Path


@dataclass(frozen=True)
class Regime:
    demand: float
    volatility: float
    attrition: float
    productivity: float
    firing: float


# Annual rates in decimals, costs in years of wages.
REGIMES = {
    "FR": (Regime(0.055, 0.065, 0.127, 0.049, 0.687), Regime(0.007, 0.124, 0.079, 0.020, 0.916)),
    "DE": (Regime(0.048, 0.114, 0.220, 0.046, 0.562), Regime(0.014, 0.105, 0.141, 0.029, 0.750)),
    "IT": (Regime(0.062, 0.100, 0.147, 0.051, 0.812), Regime(0.012, 0.162, 0.065, 0.024, 1.083)),
    "UK": (Regime(0.029, 0.086, 0.227, 0.034, 0.187), Regime(0.010, 0.116, 0.127, 0.037, 0.250)),
}

# Published (LH, LF) pairs in Table 1 parameter order, then All. Preserve printed signs.
TABLE_2 = {
    "FR": [(-0.2, -10.4), (-2.1, 0.1), (0.8, -14.7), (-0.2, -9.4), (0, 32.1), (-4.3, -17.3)],
    "DE": [(-0.2, -5.8), (0.3, 0), (1, -19.2), (-0.2, -4.4), (0, 35.3), (0.8, -10.9)],
    "IT": [(-0.4, -11), (-2.8, 0.1), (1, -26.8), (-0.3, 9), (0, 43.7), (-6.8, -27.8)],
    "UK": [(-0.1, -2.1), (-1, 0.1), (1.5, -12.4), (0, 0.5), (0, 11.5), (-0.2, -6.5)],
}
MEANS = {"FR": 1.8, "DE": 1.7, "IT": 4.0, "UK": 2.2}


def employment(p: Regime, mu=0.6, rate=0.15, hiring=0.083):
    """Return LH, LF and BB's stationary mean at A = Z = w = 1."""
    power = 1 / (1 - mu)
    if hiring == p.firing == 0:
        return (mu**power,) * 3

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

    def values(width):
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
    for _ in range(60):
        width = (left + right) / 2
        bottom, top = values(width)
        if top * lower_value < bottom * upper_value:
            left = width
        else:
            right = width
    d = lower_value / bottom
    u = d * exp(width)
    hiring_limit = (mu / u) ** power
    firing_limit = (mu / d) ** power

    # Integrate eq. (12) in log MRPL, measuring distance down from u.
    def integral(exponent):
        return -expm1(-width * exponent) / exponent if exponent else width

    exponent = 2 * slope / variance
    mean = hiring_limit * integral(exponent - power) / integral(exponent)
    if not hiring_limit <= mean <= firing_limit or abs(d * top - upper_value) > 1e-10:
        raise ArithmeticError("Inconsistent BB solution")
    return hiring_limit, firing_limit, mean


def main(output: Path):
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["country", "change", "measure", "base", "new", "pct", "BB_pct", "gap_pp"])
        for country, (first, second) in REGIMES.items():
            base = employment(first)
            cases = {
                f.name: replace(first, **{f.name: getattr(second, f.name)}) for f in fields(Regime)
            }
            cases["all"] = second
            for (name, case), reference in zip(cases.items(), TABLE_2[country], strict=True):
                if name == "all":
                    reference = (*reference, MEANS[country])
                new = employment(case)
                for i, published in enumerate(reference):
                    pct = 100 * (new[i] / base[i] - 1)
                    writer.writerow(
                        [
                            country,
                            name,
                            ("LH", "LF", "mean")[i],
                            f"{base[i]:.9f}",
                            f"{new[i]:.9f}",
                            f"{pct:.5f}",
                            published,
                            f"{pct - published:.5f}",
                        ]
                    )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2] / "data/results/bb.csv")

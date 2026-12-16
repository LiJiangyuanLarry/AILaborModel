"""Regenerate the tables and figure data for paper/ai_labor.tex."""

import csv
from dataclasses import replace
from math import exp, log
from pathlib import Path

from src.research.bb_ai import REGIMES, Regime, Technology, hours_band

BASE = Regime(0, 0.10, 0.02, 0, 0.05)


def impact(regime: Regime, price: float) -> tuple[float, ...]:
    """Employment indices and weekly hours for a firm starting at X=N=1."""
    tech = Technology(4, price)
    low, high = hours_band(regime, tech, panels=512)
    z = 0.0
    for _ in range(30):
        y, slope = tech.workload(z)
        if abs(y) < 1e-12:
            break
        z -= y / slope
    else:
        raise ArithmeticError("Hours did not converge")
    hours = min(high, max(low, exp(z)))
    jobs = exp(-tech.workload(log(hours))[0])
    target = exp(-tech.workload(0)[0])
    return 100 * target, 100 * jobs, 40 * hours, 40 * exp(z), 40 * low


def write_plot(path: Path, points):
    with path.open("w", encoding="ascii") as stream:
        stream.write("x target jobs hours retained floor\n")
        for x, outcome in points:
            stream.write(" ".join(f"{v:.9f}" for v in (x, *outcome)) + "\n")


def write_rows(path: Path, rows):
    with path.open("w", encoding="ascii") as stream:
        for name, values in rows:
            entries = [name, *(f"{v:.2f}" for v in values)]
            stream.write(" & ".join(entries) + r" \\" + "\n")


def main(root: Path):
    paper = root / "paper"
    figures, tables = paper / "figures", paper / "tables"
    figures.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    with (root / "data/results/bb_ai.csv").open(encoding="utf-8") as source:
        rows = [r for r in csv.DictReader(source) if float(r["substitution"]) == 4]
    levels, comparisons = [], []
    labels = {"illustration": "Benchmark", "FR_1": "France I", "UK_2": "United Kingdom II"}
    for row in rows:
        price = float(row["ai_price"])
        case = row["case"]
        target, jobs, hours, total, output, floor = (
            float(row[key])
            for key in (
                "target_jobs",
                "jobs",
                "weekly_hours",
                "total_hours",
                "output",
                "fire_weekly_hours",
            )
        )
        if case == "illustration":
            label = "No AI" if price == float("inf") else f"{price:.2f}"
            levels.append((label, (100 * target, 100 * jobs, hours, 100 * total, 100 * output)))
            check = impact(BASE, price)
            if abs(check[1] - 100 * jobs) + abs(check[2] - hours) > 1e-5:
                raise ArithmeticError("Check the baseline parameters against bb_ai.csv")
        if price == 1:
            regime = BASE if case == "illustration" else REGIMES[case[:2]][int(case[-1]) - 1]
            comparisons.append(
                (
                    labels[case],
                    (
                        regime.firing,
                        100 * regime.attrition,
                        100 * regime.volatility,
                        floor,
                        100 * jobs,
                        hours,
                    ),
                )
            )
    write_rows(tables / "adoption.tex", levels)
    write_rows(tables / "regimes.tex", comparisons)

    # Locate the kink before drawing the two continuous schedules.
    left, right = 0.8, 2.0
    for _ in range(35):
        price = (left + right) / 2
        _, _, _, desired, floor = impact(BASE, price)
        if desired < floor:
            left = price
        else:
            right = price
    print(f"Critical price {price:.8f}, hours {floor:.6f}")
    prices = sorted([0.8 + i / 100 for i in range(121)] + [price])
    write_plot(figures / "price.dat", ((q, impact(BASE, q)) for q in prices))
    write_plot(
        figures / "firing.dat",
        ((i / 400, impact(replace(BASE, firing=i / 400), 1.0)) for i in range(121)),
    )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2])

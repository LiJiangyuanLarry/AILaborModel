"""Regenerate the tables and figure data for paper/ai_labor.tex."""

import csv
from dataclasses import replace
from math import exp, inf, log
from pathlib import Path

from src.research.bb_ai import REGIMES, Regime, Technology, hours_band
from src.research.bb_counterexample import counterexample
from src.research.bb_retention import BASE, DISCOUNT, retention_bounds, retention_costs


def impact(
    regime: Regime,
    price: float,
    *,
    power=2.0,
    sigma=4.0,
    panels=512,
    curvature_share=1.0,
    state=0.0,
) -> tuple[float, ...]:
    """Employment index (initial = 100) and weekly hours, at state = log(X/N0)."""
    tech = Technology(sigma, price, power, curvature_share=curvature_share)
    low, high = hours_band(regime, tech, panels=panels)
    z = 0.0
    for _ in range(30):
        y, slope = tech.workload(z)
        if abs(y - state) < 1e-12:
            break
        z -= (y - state) / slope
    else:
        raise ArithmeticError("Hours did not converge")
    desired = exp(z)
    hours = min(high, max(low, desired))
    jobs = 1.0 if hours == desired else exp(state - tech.workload(log(hours))[0])
    target = exp(state - tech.workload(0)[0])
    return 100 * target, 100 * jobs, 40 * hours, 40 * exp(z), 40 * low


def decompose(jobs, hours):
    """Weekly reductions with an employment index of 100. Divide by 40 for percentage points."""
    return 40 * (100 - jobs), jobs * (40 - hours)


def hours_saved(q, cost=BASE.firing):
    _, jobs, hours, _, _ = impact(replace(BASE, firing=cost), q)
    return decompose(jobs, hours)


def write_plot(path: Path, points, *, components=False):
    with path.open("w", encoding="ascii", newline="\n") as stream:
        header = "x target jobs hours retained floor"
        stream.write(header + (" lost shorter" if components else "") + "\n")
        for x, outcome in points:
            if components:
                lost, shorter = decompose(outcome[1], outcome[2])
                outcome = (*outcome, lost / 40, shorter / 40)
            stream.write(" ".join(f"{v:.9f}" for v in (x, *outcome)) + "\n")


def write_rows(path: Path, rows, digits=2):
    with path.open("w", encoding="ascii", newline="\n") as stream:
        for name, values in rows:
            entries = [name, *(f"{v:.{digits}f}" for v in values)]
            stream.write(" & ".join(entries) + r" \\" + "\n")


def _operating_profit(tech, state, n, h):
    """Operating profit per initial worker at the specified choices (X/N0 = exp(state))."""
    labor = n * h
    q = tech.ai_price
    if q == inf:
        quantity, payment = labor, 0.0
    else:
        services = labor * (tech.marginal_cost(h) / q) ** tech.substitution
        rho = 1 - 1 / tech.substitution
        quantity = (labor**rho + services**rho) ** (1 / rho)
        payment = q * services
    revenue = exp((1 - tech.mu) * state) * quantity**tech.mu / tech.mu
    return revenue - n * tech.cost(h) - payment


def _initial_costs(tech, state, outcome):
    _, jobs, week, fixed, _ = outcome
    n, h = jobs / 100, week / 40
    equal_work = tech.cost(n * h) - n * tech.cost(h)
    operating = _operating_profit(tech, state, n, h) - _operating_profit(tech, state, 1, fixed / 40)
    waiting = operating - DISCOUNT * BASE.firing * (1 - n)
    return equal_work, operating, waiting


def initial_costs(price):
    """Annualized costs of sharing realized work, reoptimizing at N0, and waiting."""
    return _initial_costs(Technology(4, price), 0, impact(BASE, price, panels=4096))


def matched_outcomes(price, *, power=2, sigma=4, curvature_share=1.0, panels=4096):
    """Hold the conditional full-retention schedule fixed. D precedes AI in each pair.

    Return weekly hours at N0, employment indices, actual weeks, annualized
    delay losses in percent, and employment under AI at the old firing schedule.
    """
    if sigma <= 2.5:
        raise ValueError("The comparison requires substitution above demand elasticity")
    options = dict(power=power, sigma=sigma, curvature_share=curvature_share, panels=panels)
    tech = Technology(sigma, price, power, curvature_share=curvature_share)
    labor = replace(tech, ai_price=inf)
    ai = impact(BASE, price, **options)
    shared = ai[3]
    state = labor.workload(log(shared / 40))[0]
    demand = impact(BASE, inf, state=state, **options)
    if abs(demand[3] - shared) > 1e-9:
        raise ArithmeticError("The two conditional schedules differ")
    old = 100 * min(1, exp(-tech.workload(log(demand[4] / 40))[0]))
    return (
        shared,
        demand[1],
        ai[1],
        demand[2],
        ai[2],
        100 * _initial_costs(labor, state, demand)[2],
        100 * _initial_costs(tech, 0, ai)[2],
        old,
    )


def price_for_week(week):
    """Invert Phi at X=N0=1, p=2, c=1, sigma=4 in the benchmark."""
    h = week / 40
    return (h**3 / (h**-7 - 1)) ** (1 / 3)


def write_comparisons(tables):
    matched = []
    for price in (1.50, price_for_week(38), 1.25, 1.00, 0.80):
        matched.append((f"{price:.4f}", matched_outcomes(price)[:-1]))
    write_rows(tables / "matched.tex", matched, digits=3)

    bounds = []
    for q in (inf, 1.50, 1.25, 1.00, 0.80):
        attrition, fixed = retention_bounds(q, 1)
        attrition_inc, fixed_inc = retention_bounds(q, 1, incremental=True)
        _, quarter_inc = retention_bounds(q, 0.25, incremental=True)
        levels = (*fixed, *fixed_inc, *quarter_inc, attrition[0], attrition_inc[0])
        bounds.append(("No AI" if q == inf else f"{q:.2f}", tuple(100 * v for v in levels)))
    write_rows(tables / "floor.tex", bounds, digits=4)

    rows = []
    for c, prices in ((0.5, (1.0, 0.6, 0.35, 0.20)), (0.02, (0.70, 0.50, 0.20))):
        for q in prices:
            x = counterexample(q, panels=2048, curvature_share=c)
            values = x.a_f, x.xi_f, x.xi_h, x.a_h, 100 * x.jobs, x.weekly_hours
            rows.append((f"{c:.2f} & {q:.2f}", values))
    write_rows(tables / "nonces.tex", rows, digits=5)


def initial_conditions(week):
    """Benchmark firing threshold and output change, relative to the firm's own initial week."""
    state = 3.5 * log(week / 40)
    low, high = hours_band(BASE, Technology(4, inf))
    if not low < week / 40 < high:
        raise ValueError("Starting schedule outside the no-AI band")

    def threshold_gap(q):
        tech = Technology(4, q)
        floor, _ = hours_band(BASE, tech, panels=512)
        return tech.workload(log(floor))[0] - state, floor

    left, right = 0.5, 2.0
    for _ in range(30):
        if threshold_gap(right)[0] <= 0:
            break
        right *= 2
    else:
        raise ArithmeticError("Could not bracket the firing threshold")
    for _ in range(36):
        q = (left + right) / 2
        gap, floor = threshold_gap(q)
        if gap > 0:
            left = q
        else:
            right = q
    if abs(gap) > 1e-8:
        raise ArithmeticError("The firing threshold is outside the search range")
    output = floor / (week / 40) * (1 + (floor / q) ** 3) ** (4 / 3)
    _, jobs, actual, _, _ = impact(BASE, 1, state=state, panels=4096)
    return q, 100 * (output - 1), jobs, actual, jobs * (week - actual)


def write_extensions(tables):
    costs = []
    # First vary the linear component at p=2, then hold C(0)=1/4 fixed.
    for p, c in ((2, 1), (2, 0.5), (2, 0.25), (2, 0.1), (2, 0.05), (1.5, 0.75), (4, 1 / 3)):
        _, jobs, week, fixed, _ = impact(BASE, 1, power=p, curvature_share=c, panels=4096)
        lost, shorter = decompose(jobs, week)
        costs.append(
            (f"{p:g}", (c, 100 * c * (1 - 1 / p), fixed, jobs, week, 100 * lost / (lost + shorter)))
        )
    write_rows(tables / "costs.tex", costs)

    retention = []
    for q in (1.50, 1.25, 1.00, 0.80):
        quarter = retention_costs(q, 0.25)
        year = retention_costs(q, 1.0)
        values = (*initial_costs(q), *quarter, *year)
        retention.append((f"{q:.2f}", tuple(100 * v for v in values)))
    write_rows(tables / "retention.tex", retention, digits=4)
    write_rows(
        tables / "initial.tex",
        [
            (f"{week:g}", (q, gain, jobs, h, shorter / week))
            for week in (38, 38.5, 39, 40, 41)
            for q, gain, jobs, h, shorter in [initial_conditions(week)]
        ],
        digits=3,
    )

    # A common productivity jump changes X/N0 by (A1/A0)^(epsilon-1).
    joint = []
    for factor in (1, 1.1, 1.15, 1.25, 1.3, 1.5):
        target, jobs, week, _, _ = impact(BASE, 1, state=1.5 * log(factor), panels=4096)
        joint.append((f"{factor:.2f}", (target, jobs, week, jobs * week / 40)))
    write_rows(tables / "joint.tex", joint)


def write_demand_comparison(figures, points):
    """Match the schedule at the inherited headcount via a labor-only demand contraction."""
    floor, _ = hours_band(BASE, Technology(4, inf))
    with (figures / "demand.dat").open("w", encoding="ascii", newline="\n") as stream:
        stream.write("fixed ai_jobs ai_hours demand_jobs demand_hours\n")
        for _, (_, jobs, hours, fixed, _) in points:
            demand_hours = max(fixed, 40 * floor)
            demand_jobs = 100 * (fixed / demand_hours) ** 3.5
            values = fixed, jobs, hours, demand_jobs, demand_hours
            stream.write(" ".join(f"{v:.9f}" for v in values) + "\n")


def main(root: Path):
    paper = root / "paper"
    figures, tables = paper / "figures", paper / "tables"
    figures.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    with (root / "data/results/bb_ai.csv").open(encoding="utf-8") as source:
        rows = [r for r in csv.DictReader(source) if float(r["substitution"]) == 4]
    levels, comparisons, savings = [], [], []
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
            if price != float("inf"):
                lost, shorter = decompose(100 * jobs, hours)
                saved = lost + shorter
                savings.append((label, (saved / 40, lost / 40, shorter / 40, 100 * lost / saved)))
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
    if len(levels) != 6 or len(comparisons) != 3:
        raise ArithmeticError("Regenerate the complete set of price experiments in bb_ai.csv")
    write_rows(tables / "adoption.tex", levels)
    write_rows(tables / "regimes.tex", comparisons)
    write_rows(tables / "savings.tex", savings)

    variations = []
    for cost, power, sigma in (
        (0.05, 2, 4),
        (0.15, 2, 4),
        (0.25, 2, 4),
        (0.05, 1.25, 4),
        (0.05, 4, 4),
        (0.05, 2, 3),
        (0.05, 2, 6),
    ):
        _, jobs, hours, _, _ = impact(
            replace(BASE, firing=cost), 1, power=power, sigma=sigma, panels=4096
        )
        lost, shorter = decompose(jobs, hours)
        saved = lost + shorter
        variations.append(
            (
                f"{cost:.2f}",
                (power, sigma, jobs, hours, saved / 40, shorter / 40, 100 * lost / saved),
            )
        )
    write_rows(tables / "sensitivity.tex", variations)
    write_extensions(tables)
    write_comparisons(tables)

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
    left, right = 0.8, price
    for _ in range(35):
        half = (left + right) / 2
        lost, shorter = hours_saved(half)
        if lost > shorter:
            left = half
        else:
            right = half
    if abs(lost - shorter) > 1e-5 or not 0.8 < half < price < 2:
        raise ArithmeticError("Expected both crossings in the plotted price range")
    (figures / "thresholds.tex").write_text(
        f"\\def\\qFire{{{price:.9f}}}\n\\def\\qHalf{{{half:.9f}}}\n", encoding="ascii", newline="\n"
    )
    demand_price = price_for_week(impact(BASE, inf)[4])
    print(f"First firing by the demand comparison at q = {demand_price:.9f}")
    prices = sorted(
        [0.8 + i / 100 for i in range(121)] + [price, half, demand_price, price_for_week(38)]
    )
    points = [(q, impact(BASE, q)) for q in prices]
    write_plot(figures / "price.dat", points, components=True)
    write_demand_comparison(figures, points)
    write_plot(
        figures / "firing.dat",
        ((i / 400, impact(replace(BASE, firing=i / 400), 1.0)) for i in range(121)),
    )


if __name__ == "__main__":
    main(Path(__file__).resolve().parents[2])

"""Print the additional comparisons in docs/design/ai-paper-discussion.md."""

from dataclasses import replace
from math import exp, inf, log

from src.research.bb import REGIMES
from src.research.bb_ai import Technology, hours_band
from src.research.paper_ai import BASE, hours_saved, impact


def crossing(gap, left, right):
    """Locate a positive-to-negative crossing."""
    if not gap(left) > 0 > gap(right):
        raise ValueError("Threshold is outside the search interval")
    for _ in range(30):
        mid = (left + right) / 2
        if gap(mid) > 0:
            left = mid
        else:
            right = mid
    return (left + right) / 2


def price_threshold(regime, initial_hours=40):
    initial_state = 3.5 * log(initial_hours / 40)

    def firing_state(q):
        tech = Technology(4, q)
        low, _ = hours_band(regime, tech)
        return tech.workload(log(low))[0] - initial_state

    return crossing(firing_state, 0.1, 5.0)


def output_ratio(q):
    _, jobs, hours, _, _ = impact(BASE, q)
    h = hours / 40
    return jobs / 100 * h * (1 + (h / q) ** 3) ** (4 / 3)


def main(prices, cost_powers):
    def majority_gap(q):
        lost, shorter = hours_saved(q)
        return lost - shorter

    half = crossing(majority_gap, 0.8, 1.5)
    print(f"Equal contributions at q={half:.7f}")
    print("q  F  jobs  hours  saved  lost_positions  shorter_weeks  position_share_pct")
    for q, cost in [(q, BASE.firing) for q in (*prices, half)] + [(1, 0.15), (1, 0.25)]:
        _, jobs, hours, _, _ = impact(replace(BASE, firing=cost), q)
        lost, shorter = hours_saved(q, cost)
        saved = lost + shorter
        print(
            f"{q:.5f} {cost:.2f} {jobs:.4f} {hours:.4f} {saved:.4f} "
            f"{lost:.4f} {shorter:.4f} {100 * lost / saved:.4f}"
        )

    # At X = N = 1, no AI and p = 2, log(X/N) = 3.5 log(h).
    floor, _ = hours_band(BASE, Technology(4, inf))
    print(
        "q  fixed_hours  AI_jobs  AI_hours  matched_Z  demand_jobs  demand_hours  "
        "demand_jobs_matching_target"
    )
    for q in prices:
        target, jobs, hours, fixed, _ = impact(BASE, q)
        z = (fixed / 40) ** 3.5
        demand_hours = max(fixed, 40 * floor)
        demand_jobs = 100 * (fixed / demand_hours) ** 3.5
        same_target = min(100, target / floor**3.5)
        print(
            f"{q:.2f} {fixed:.4f} {jobs:.4f} {hours:.4f} {z:.6f} "
            f"{demand_jobs:.4f} {demand_hours:.4f} {same_target:.4f}"
        )

    print("p  sigma  jobs  hours  share_pct")
    for p, sigma in [(p, 4) for p in cost_powers] + [(2, 3), (2, 6)]:
        tech = Technology(sigma, 1, p)
        low, _ = hours_band(BASE, tech)
        # All cases have sigma > epsilon and start at the no-AI optimum.
        state = tech.workload(log(low))[0]
        if state > 0:
            n, h = exp(-state), low
        else:
            n, h = 1, crossing(lambda h: -tech.workload(log(h))[0], low, 1)
        print(f"{p} {sigma} {100 * n:.4f} {40 * h:.4f} {100 * (1 - n) / (1 - n * h):.4f}")

    for name, regime in (("Base", BASE), ("FR I", REGIMES["FR"][0]), ("UK II", REGIMES["UK"][1])):
        q = price_threshold(regime)
        low, _ = hours_band(regime, Technology(4, q))
        print(f"{name}  q_c={q:.6f}  hours={40 * low:.4f}")
        if regime == BASE:
            print(f"Output at threshold: {output_ratio(q):.6f}")

    for ratio in (1.1, 1.2, 1.3):
        q = crossing(lambda price: output_ratio(price) - ratio, 1, 3)
        _, jobs, hours, _, _ = impact(BASE, q)
        print(f"Output={ratio}  q={q:.5f}  jobs={jobs:.4f}  hours={hours:.4f}")

    for initial_hours in (38.5, 39, 40, 41):
        q = price_threshold(BASE, initial_hours)
        low, _ = hours_band(BASE, Technology(4, q))
        ratio = low / (initial_hours / 40) * (1 + (low / q) ** 3) ** (4 / 3)
        print(f"Initial hours={initial_hours}  q_c={q:.5f}  output ratio={ratio:.6f}")

    def firing_gap(cost):
        *_, fixed, floor_hours = impact(replace(BASE, firing=cost), 1)
        return floor_hours - fixed

    print(f"F_c={crossing(firing_gap, 0, 0.3):.6f}")


if __name__ == "__main__":
    main(prices=(1.5, 1.25, 1, 0.8), cost_powers=(1.25, 1.5, 2, 4))

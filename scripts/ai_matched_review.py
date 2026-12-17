"""One-off review of the Figure 4 counterfactual and retention incentives.

Run uv run --no-project --python 3.12 -m scripts.ai_matched_review from the root.
All jobs use a base of 100. Gamma is the annualized percentage of the original
standard-hours labor bill. Each row holds fixed the schedule at 100 jobs.
"""

from math import exp, inf, isclose, log

from src.research.bb_ai import Technology
from src.research.bb_retention import BASE, DISCOUNT
from src.research.paper_ai import impact, initial_costs


def loss_rate(tech, state, jobs, week, shared):
    """Profit difference from (27) in the two separate demand states."""

    def profit(n, h):
        labor = n * h
        sigma = tech.substitution
        q = tech.ai_price
        if q == inf:
            quantity, payment = labor, 0.0
        else:
            services = labor * (tech.marginal_cost(h) / q) ** sigma
            rho = 1 - 1 / sigma
            quantity = (labor**rho + services**rho) ** (1 / rho)
            payment = q * services
        revenue = exp((1 - tech.mu) * state) * quantity**tech.mu / tech.mu
        return revenue - n * tech.cost(h) - payment

    n = jobs / 100
    return 100 * (profit(n, week / 40) - profit(1, shared / 40) - DISCOUNT * BASE.firing * (1 - n))


def compare(price, panels, c=1.0, p=2.0, sigma=4.0):
    options = dict(curvature_share=c, power=p, sigma=sigma, panels=panels)
    ai = Technology(sigma, price, p, curvature_share=c)
    demand = Technology(sigma, inf, p, curvature_share=c)
    _, na, ha, shared, _ = impact(BASE, price, **options)
    state = demand.workload(log(shared / 40))[0]
    _, nd, hd, matched, floor = impact(BASE, inf, state=state, **options)
    assert isclose(shared, matched, abs_tol=1e-9)
    ga = loss_rate(ai, 0.0, na, ha, shared)
    gd = loss_rate(demand, state, nd, hd, shared)
    # Use the old firing schedule in the AI technology. This intermediate
    # allocation is an accounting exercise, not a second optimal policy.
    middle = 100 * min(1, exp(-ai.workload(log(floor / 40))[0]))
    assert nd + 1e-8 >= middle >= na - 1e-8
    if na < 100 - 1e-8:
        assert nd > na and hd < ha and nd * hd > na * ha and gd < ga
    else:
        assert nd == 100 and abs(ha - hd) < 1e-8 and abs(ga) + abs(gd) < 1e-8
    if (c, p, sigma) == (1, 2, 4):
        assert isclose(ga / 100, initial_costs(price)[2], abs_tol=1e-9)
    return shared, nd, middle, na, hd, ha, gd, ga, exp(state)


def main(panels):
    print(
        "    q     shared     jobs-D  old-floor     jobs-A    hours-D"
        "    hours-A    Gamma-D    Gamma-A     X-D/X0"
    )
    prices = (1.50, 1.27, 1.25, 1.177343881, 1.0, 0.8)
    max_change = 0.0
    for c, p, sigma in (
        (1, 2, 4),
        (0.25, 2, 4),
        (0.75, 1.5, 4),
        (1 / 3, 4, 4),
        (1, 2, 3),
        (1, 2, 6),
    ):
        for price in prices:
            coarse = compare(price, panels, c, p, sigma)
            fine = compare(price, 2 * panels, c, p, sigma)
            max_change = max(max_change, *(abs(x - y) for x, y in zip(coarse, fine, strict=True)))
            if (c, p, sigma) == (1, 2, 4):
                print(f"{price:5.3f}", *(f"{x:10.6f}" for x in fine))
    print(f"Max grid change over 36 matched pairs: {max_change:.2e}")
    # At X=N0, Phi(log h, q)=0 iff q^3=h^3/(h^(-7)-1) in this benchmark.
    floor = impact(BASE, inf, panels=2 * panels)[-1] / 40
    crossing = (floor**3 / (floor**-7 - 1)) ** (1 / 3)
    assert abs(compare(crossing, 2 * panels)[0] - 40 * floor) < 1e-8
    print(f"Price at which the matched demand shock reaches firing: {crossing:.9f}")


if __name__ == "__main__":
    main(panels=1024)

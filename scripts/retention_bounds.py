"""One-off check of the cost of allowing expansion during a retention commitment.

From the repository root run `uv run python -m scripts.retention_bounds`.
Inputs are the model benchmark, the four retention-table prices and no AI.
Prints discounted losses as percentages of initial annual payroll. No file output.

Write B for the prescribed headcount and Z=N-B >= 0 for extra jobs. Integrating
the cost H dZ by parts offsets the terminal gain, at most H Z(T). Ignoring the
cost (H+F) of any subsequent cuts gives a bound U on the value of expansion:
integrate the pointwise maximum of pi(X,B+Z)-pi(X,B)-(r+delta)H Z. This is a
relaxation, since the maximizing Z need not be dynamically optimal.
"""

from math import erfc, exp, fsum, inf, log, log1p, sqrt

from src.research.bb_ai import Technology, hours_band
from src.research.bb_retention import BASE, DISCOUNT, DRIFT, HIRE, RATE, VAR, retention_costs


def occupation(z, drift, years):
    """Integral of exp(-rt) Pr(drift*t + nu*W_t > z) for positive z.

    Integrate the normal tail by parts in time. Completing the square in its
    derivative gives two normal tails with drifts +/-sqrt(drift^2+2*r*nu^2).
    """
    d = sqrt(drift**2 + 2 * RATE * VAR)

    def tail(b):
        return 0.5 * erfc((z - b * years) / sqrt(2 * VAR * years))

    integral = sum(0.5 * (1 + drift / b) * exp((drift - b) * z / VAR) * tail(b) for b in (d, -d))
    return (integral - exp(-RATE * years) * tail(drift)) / RATE


def gain_bound(tech, years, drift, start, panels):
    """Integrate X exp(-y) [m(y)-lambda H] above start, in log hours u."""
    # With c=1, p=2, sigma=4, y(u) >= (1+epsilon)*u. The upper limit
    # therefore covers at least 12 standard deviations of the tilted normal.
    end = (drift * years + 12 * BASE.volatility * sqrt(years)) / (1 + tech.demand_elasticity)
    step = (end - start) / panels

    def term(i):
        u = start + i * step
        y, slope = tech.workload(u)
        gap = tech.marginal_profit(u) - DISCOUNT * HIRE
        weight = 1 if i in (0, panels) else 2 + 2 * (i % 2)
        return weight * slope * exp(-y) * gap * occupation(y, drift, years)

    return step * fsum(term(i) for i in range(panels + 1)) / 3


def bounds(q, years, panels):
    """Return lower and upper losses and the pointwise expansion bound U."""
    tech = Technology(4, q)
    wait, fixed = retention_costs(q, years, panels)
    # At the pointwise optimum, m=(exp(2u)-1)/2 equals (r+delta)H.
    start = 0.5 * log1p(2 * DISCOUNT * HIRE)
    # Weighting by X shifts the drift of log(X/B) upward by nu^2.
    u_wait = gain_bound(tech, years, DRIFT + VAR, start, panels)
    u_fixed = gain_bound(tech, years, VAR / 2, start, panels)

    # For the attrition path, a tighter bound is available. The firing part
    # of -R increases with N, and the intervention losses are nonnegative.
    # Thus at most the hiring part of -R evaluated at B can be recovered.
    hire = log(hours_band(BASE, tech)[1])
    hiring_tail = gain_bound(tech, years, DRIFT + VAR, hire, panels)
    if not 0 <= hiring_tail <= min(wait, u_wait) or not 0 <= u_fixed <= fixed:
        raise ArithmeticError("Check quadrature of the expansion bounds")
    return {
        "Wait": (wait - hiring_tail, wait, u_wait),
        "Fixed": (fixed - u_fixed, fixed, u_fixed),
    }


def main(panels):
    print(f"Percent of initial annual payroll. Grid change: {panels} to {2 * panels} panels.")
    print("U bounds the gain from expansion. Wait uses the tighter hiring-tail bound.")
    print("Change vs no AI compares the costs of the same floor under the two prices.")
    print("Grid change is a numerical diagnostic, not a certified error bound.")
    print("    q    T  Floor      Lower      Upper          U     Change vs no AI      Grid change")
    for years in (0.25, 1.0):
        for q in (inf, 1.5, 1.25, 1.0, 0.8):
            coarse = bounds(q, years, panels)
            fine = bounds(q, years, 2 * panels)
            if q == inf:
                baseline = fine
            for name, (low, high, gain) in fine.items():
                a, b, _ = baseline[name]
                change = "          --          --"
                if q != inf:
                    change = f"{100 * (low - b):12.7f}{100 * (high - a):12.7f}"
                error = max(abs(x - y) for x, y in zip(coarse[name], fine[name], strict=True))
                shown = "<1e-7" if 100 * gain < 1e-7 else f"{100 * gain:.7f}"
                print(
                    f"{q:5.2f} {years:4.2f}  {name:5} {100 * low:10.7f} {100 * high:10.7f}"
                    f" {shown:>10}{change} {100 * error:13.2e}"
                )


if __name__ == "__main__":
    main(panels=256)

"""One-off checks for the referee report. Run with python -m scripts.referee_checks."""

from math import exp, log, sqrt

from src.research.bb_ai import Technology, hours_band
from src.research.paper_ai import BASE, impact


def workload(h, c):
    # q=1, p=2. C_c(h)=(1-c)h+c(1+h^2)/2. The marginal hourly cost is w.
    w = 1 - c + c * h
    return log(h) + 2.5 * log(w) + 0.5 * log(1 + w**3)


def boundaries(c, initial, panels):
    """Solve the two integrated-by-parts moments in levels of h, at q=1."""
    b = BASE.attrition - BASE.volatility**2 / 2
    lam = 0.15 + BASE.attrition
    var = BASE.volatility**2
    roots = [(-b + sign * sqrt(b**2 + 2 * var * lam)) / var for sign in (1, -1)]

    def row(alpha, low, high):
        anchor = workload(low if alpha > 0 else high, c)

        def weight(h):
            return exp(-alpha * (workload(h, c) - anchor))

        def slope(h):
            w = 1 - c + c * h
            return 1 / h + c / w * (2.5 + 1.5 * w**3 / (1 + w**3))

        step = (high - low) / panels
        total = 0.0
        for i in range(panels + 1):
            h = low + step * i
            factor = 1 if i in (0, panels) else 2 + 2 * (i % 2)
            total += factor * weight(h) * c * h
        left = weight(low) * (c * (low**2 - 1) / 2 + lam * BASE.firing)
        right = weight(high) * (c * (high**2 - 1) / 2 - lam * 0.083)
        return (
            left - right + step * total / 3,
            -alpha * slope(low) * left,
            alpha * slope(high) * right,
        )

    low, high = initial
    for _ in range(25):
        f, a, d = row(roots[0], low, high)
        g, e, j = row(roots[1], low, high)
        if max(abs(f), abs(g)) < 1e-12:
            assert c * (1 - low**2) / 2 > lam * BASE.firing
            assert c * (high**2 - 1) / 2 > lam * 0.083
            return low, high
        det = a * j - d * e
        low += (d * g - j * f) / det
        high += (e * f - a * g) / det
    raise ArithmeticError("Continuation failed")


def cost_check(panels):
    base = hours_band(BASE, Technology(4, 1))
    band = base
    results = {}
    for i in range(40, 1, -1):
        c = i / 40
        band = boundaries(c, band, panels)
        if i == 40:
            assert max(abs(x - y) for x, y in zip(base, band)) < 1e-8
        if i not in (40, 20, 10, 8, 6, 4, 2):
            continue
        left, right = 0, 1
        for _ in range(55):
            h = (left + right) / 2
            if workload(h, c) < 0:
                left = h
            else:
                right = h
        actual = max(h, band[0])
        n = 1 if actual == h else exp(-workload(actual, c))
        results[c] = (*band, 40 * h, n * 100, 40 * actual, 100 * (1 - n) / (1 - n * actual))
    return results


def profit(q, n, h):
    services = n * h * (h / q) ** 4
    composite = ((n * h) ** 0.75 + services**0.75) ** (4 / 3)
    return composite**0.6 / 0.6 - n * (1 + h**2) / 2 - q * services


def main(panels):
    coarse, fine = cost_check(panels), cost_check(2 * panels)
    error = max(abs(x - y) for c in fine for x, y in zip(coarse[c], fine[c]))
    print("Largest change on doubling panels", error)
    print("c, firing h, hiring h, retained week, jobs, actual week, job share (%)")
    for c, values in fine.items():
        print(c, *(round(x, 6) for x in values))

    print("q, operating gain, cost of earlier firing, delay loss rate (% of initial payroll)")
    for q in (1.5, 1.25, 1, 0.8):
        _, jobs, hours, retained, _ = impact(BASE, q, panels=4096)
        n = jobs / 100
        gain = profit(q, n, hours / 40) - profit(q, 1, retained / 40)
        cost = (0.15 + BASE.attrition) * BASE.firing * (1 - n)
        print(q, 100 * gain, 100 * cost, 100 * (gain - cost))
        if q in (1, 0.8):
            ratio = n * (38 / 40) ** 3.5
            print(
                "38h start: jobs, shorter weeks, share",
                100 * ratio,
                100 * ratio * (38 - hours),
                38 * (1 - ratio) / (38 - ratio * hours),
            )

    _, n1, h1, _, _ = impact(BASE, 1.25)
    _, n2, h2, _, _ = impact(BASE, 1)
    print("Fewer retained workers, schedule effect", (n1 - n2) * (40 - h1), n2 * (h2 - h1))

    def endpoints(tau):
        tech = Technology(4, exp(tau))
        f, h = hours_band(BASE, tech)
        return tech.workload(log(f))[0], tech.workload(log(h))[0], log(f), log(h)

    for step in (1e-3, 1e-4, 1e-5):
        print(
            "log price step, derivatives of yF, yH, log hF, log hH",
            step,
            [(x - y) / (2 * step) for x, y in zip(endpoints(step), endpoints(-step))],
        )


if __name__ == "__main__":
    main(panels=512)

"""Manuscript figures drawn from the model experiments."""

from collections.abc import Generator, Iterator
from contextlib import contextmanager
from dataclasses import dataclass

from matplotlib import rc_context
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.ticker import StrMethodFormatter

from ai_labor.experiments.adoption import Displacement
from ai_labor.experiments.comparisons import DemandPoint
from ai_labor.experiments.results import CurvePoint, Thresholds

INK = "#123E60"
COPPER = "#AC491D"
PRICE_LABEL = r"Effective AI price $q$ (decreasing)"


@contextmanager
def paper_style() -> Generator[None]:
    """Use the bundled STIX fonts without changing the caller's plotting defaults."""
    with rc_context(
        {
            "font.family": "serif",
            "font.serif": ["STIXGeneral"],
            "mathtext.fontset": "stix",
            "font.size": 10,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "0.38",
            "axes.linewidth": 0.65,
            "axes.axisbelow": True,
            "legend.fontsize": 9,
            "legend.edgecolor": "none",
            "legend.framealpha": 1.0,
            "legend.borderpad": 0.25,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "xtick.color": "0.22",
            "ytick.color": "0.22",
            "pdf.fonttype": 42,
            "text.usetex": False,
        }
    ):
        yield


@dataclass(frozen=True)
class Curves:
    prices: list[CurvePoint]
    demand: list[DemandPoint]
    firing: list[CurvePoint]
    thresholds: Thresholds
    displacement: Displacement


def _axis(ax: Axes, xlabel: str, limits: tuple[float, float], ticks: list[float]) -> None:
    ax.set_xlabel(xlabel)
    ax.set_xticks(ticks)
    ax.set_xlim(*limits)
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:g}"))
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:g}"))
    ax.grid(axis="y", color="0.88", linewidth=0.55)


def _panels(
    xlabel: str,
    limits: tuple[float, float],
    ticks: list[float],
    *,
    employment: str = "Employment index",
) -> tuple[Figure, Axes, Axes]:
    fig = Figure(figsize=(6.6, 3.05), layout="constrained")
    jobs = fig.add_subplot(1, 2, 1)
    hours = fig.add_subplot(1, 2, 2)
    jobs.set_title(f"(a) {employment}")
    hours.set_title("(b) Weekly hours per worker")
    for ax in (jobs, hours):
        _axis(ax, xlabel, limits, ticks)
    return fig, jobs, hours


def _actual(ax: Axes, x: list[float], y: list[float], label: str = "On impact") -> None:
    ax.plot(x, y, color=INK, linewidth=1.55, label=label)


def _alternative(ax: Axes, x: list[float], y: list[float], label: str) -> None:
    ax.plot(x, y, color=COPPER, linewidth=1.3, linestyle="--", label=label)


def demand_figure(points: list[DemandPoint]) -> Figure:
    fig, jobs, hours = _panels(
        "Weekly hours if all workers stay",
        (39.5, 35.3),
        [36, 37, 38, 39],
        employment="Employment retained (%)",
    )
    x = [p.retained_hours for p in points]
    for ax in (jobs, hours):
        ax.axvline(38, color="0.42", linestyle=":", linewidth=0.95)
    _actual(jobs, x, [p.ai_jobs for p in points], "Cheaper AI")
    _alternative(jobs, x, [p.demand_jobs for p in points], "Lower demand")
    jobs.set(ylim=(68, 103), yticks=[70, 80, 90, 100])
    jobs.legend(loc="lower left")
    _actual(hours, x, [p.ai_hours for p in points], "Cheaper AI")
    _alternative(hours, x, [p.demand_hours for p in points], "Lower demand")
    hours.set(ylim=(37.6, 39.5), yticks=[38, 38.5, 39, 39.5])
    hours.legend(loc="upper right")
    return fig


def savings_figure(points: list[CurvePoint], thresholds: Thresholds) -> Figure:
    fig = Figure(figsize=(6.6, 3.3), layout="constrained")
    ax = fig.add_subplot()
    _axis(ax, PRICE_LABEL, (2, 0.8), [0.8, 1, 1.2, 1.4, 1.6, 1.8, 2])
    ax.set(
        ylabel="Share of initial weekly hours saved (%)", ylim=(0, 34), yticks=list(range(0, 31, 5))
    )
    x = [p.x for p in points]
    shorter = [p.outcome.shorter for p in points]
    total = [p.outcome.saved for p in points]
    ax.fill_between(
        x,
        0,
        shorter,
        color="#416580",
        edgecolor=INK,
        linewidth=0.9,
        label="Shorter weeks for retained workers",
    )
    ax.fill_between(
        x, shorter, total, color="#DAAD99", edgecolor=COPPER, linewidth=0.9, label="Fewer positions"
    )
    ax.legend(loc="upper left", fontsize=10)
    for price, height, name, subscript, offset, style in (
        (thresholds.firing, 22.5, "Firing threshold", "c", -5, "--"),
        (thresholds.equal, 27.5, "Equal contributions", "1/2", 5, ":"),
    ):
        ax.plot([price, price], [0, height], color="0.22", linewidth=1.0, linestyle=style)
        label = f"{name}\n" + rf"$q_{{{subscript}}}={price:.3f}$"
        ax.annotate(
            label,
            (price, height),
            xytext=(offset, 0),
            textcoords="offset points",
            ha="right" if offset < 0 else "left",
            va="center",
            fontsize=9.5,
        )
    return fig


def price_figure(points: list[CurvePoint], thresholds: Thresholds) -> Figure:
    fig, jobs, hours = _panels(PRICE_LABEL, (2, 0.8), [0.8, 1.1, 1.4, 1.7, 2])
    x = [p.x for p in points]
    for ax in (jobs, hours):
        ax.axvline(thresholds.firing, color="0.42", linestyle=":", linewidth=0.95)
    _actual(jobs, x, [p.outcome.jobs for p in points])
    _alternative(jobs, x, [p.outcome.target_jobs for p in points], "Frictionless")
    jobs.set(ylim=(54, 104), yticks=[60, 70, 80, 90, 100])
    jobs.legend(loc="lower left")
    _alternative(hours, x, [p.outcome.retained_hours for p in points], "Fixed headcount")
    _actual(hours, x, [p.outcome.weekly_hours for p in points])
    hours.set(ylim=(35, 40), yticks=[35, 36, 37, 38, 39, 40])
    hours.legend(loc="lower left")
    return fig


def displacement_figure(data: Displacement) -> Figure:
    fig = Figure(figsize=(6.6, 2.9), layout="constrained")
    weights, response = fig.subplots(1, 2)
    x = data.hours
    for ax in (weights, response):
        _axis(ax, "Weekly hours per worker", (x[0], x[-1]), [38.5, 39.5, 40.5, 41.5])
    weights.set_title("(a) Weight per hour")
    _actual(weights, x, data.firing, "Dismissal")
    _alternative(weights, x, data.hiring, "Hiring")
    weights.set_ylim(bottom=0)
    weights.legend(loc="upper center")
    response.set_title("(b) Displacement elasticity")
    response.plot(x, data.local, color="0.15", linewidth=1.6)
    response.axhline(data.xi_f, color=INK, linewidth=1.55)
    response.axhline(data.xi_h, color=COPPER, linestyle="--", linewidth=1.3)
    for i, name, value, color, align in (
        (0, "H", data.xi_h, COPPER, "left"),
        (-1, "F", data.xi_f, INK, "right"),
    ):
        response.annotate(
            rf"$\xi_{name}={value:.3f}$",
            (x[i], value),
            xytext=(4 if i == 0 else -4, 4),
            textcoords="offset points",
            color=color,
            ha=align,
        )
    return fig


def firing_figure(points: list[CurvePoint]) -> Figure:
    fig, jobs, hours = _panels(r"Firing cost $F$", (0, 0.30), [0, 0.1, 0.2, 0.3])
    x = [p.x for p in points]
    _actual(jobs, x, [p.outcome.jobs for p in points])
    jobs.set(ylim=(78, 103), yticks=[80, 85, 90, 95, 100])
    _alternative(hours, x, [p.outcome.firing_hours for p in points], "Firing boundary")
    _actual(hours, x, [p.outcome.weekly_hours for p in points])
    hours.set(ylim=(36, 39), yticks=[36, 37, 38, 39])
    hours.legend(loc="upper right")
    return fig


def figures(curves: Curves) -> Iterator[tuple[str, Figure]]:
    yield "demand", demand_figure(curves.demand)
    yield "savings", savings_figure(curves.prices, curves.thresholds)
    yield "price", price_figure(curves.prices, curves.thresholds)
    yield "weights", displacement_figure(curves.displacement)
    yield "firing", firing_figure(curves.firing)

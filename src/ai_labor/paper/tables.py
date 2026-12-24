"""Format numerical rows. The manuscript owns captions, labels and column headings."""

from dataclasses import dataclass
from math import inf

from ai_labor.experiments.commitments import Commitment, Floor
from ai_labor.experiments.comparisons import Matched
from ai_labor.experiments.results import Adoption, Impact
from ai_labor.experiments.sensitivity import (
    CostCase,
    InitialConditions,
    VariableElasticityCase,
    Variation,
)
from ai_labor.parameters import Benchmark


@dataclass(frozen=True)
class TableData:
    parameters: Benchmark
    adoption: list[Adoption]
    matched: list[tuple[float, Matched]]
    commitments: list[Commitment]
    floors: list[Floor]
    costs: list[CostCase]
    initial: list[tuple[float, InitialConditions]]
    nonces: list[VariableElasticityCase]
    sensitivity: list[Variation]
    joint: list[tuple[float, Impact]]


def _parameters(p: Benchmark) -> str:
    regime = p.regime
    growth = f"{regime.demand:.2f}"
    if regime.demand != regime.productivity:
        growth += f", {regime.productivity:.2f}"
    return rf"""\multicolumn{{3}}{{l}}{{\emph{{Parameters from \citet{{BB}}, Table~1}}}}\\
\(\mu\) & {p.mu:.2f} & Revenue elasticity with respect to output\\
\(r\) & {p.rate:.2f} & Annual discount rate\\
\(H\) & {p.hiring:.3f} & Cost per hire\\
\midrule
\multicolumn{{3}}{{l}}{{\emph{{Parameters chosen for the illustration}}}}\\
\(\sigma\) & {p.substitution:.2f} & Elasticity of substitution between labor and AI\\
\(p\) & {p.power:.2f} & Power in the variable cost of hours\\
\(c\) & {p.curvature_share:.2f} & Weight on fixed and convex costs\\
\(F\) & {regime.firing:.2f} & Cost per dismissal\\
\(\delta\) & {regime.attrition:.2f} & Annual natural attrition rate\\
\(\sigma_z\) & {regime.volatility:.2f} & Annual demand volatility\\
\(\theta_z,\theta_a\) & {growth} & Demand and common productivity growth\\
"""


def _price(q: float) -> str:
    return "No AI" if q == inf else f"{q:.2f}"


def _row(label: str, *values: float, digits: int = 2) -> str:
    entries = (label, *(f"{value:.{digits}f}" for value in values))
    return " & ".join(entries) + r" \\" + "\n"


def render_tables(data: TableData) -> dict[str, str]:
    """Map manuscript input names to ready-to-insert tabular rows."""
    labels = {"illustration": "Benchmark", "FR_1": "France I", "UK_2": "United Kingdom II"}
    adoption: list[str] = []
    savings: list[str] = []
    regimes: list[str] = []
    for experiment in data.adoption:
        q, case, point = experiment.price, experiment.case, experiment.outcome
        if case == "illustration":
            adoption.append(
                _row(
                    _price(q),
                    point.target_jobs,
                    point.jobs,
                    point.weekly_hours,
                    point.total_hours,
                    point.output,
                )
            )
            if q != inf:
                savings.append(
                    _row(_price(q), point.saved, point.lost, point.shorter, point.job_share)
                )
        if q == 1:
            regime = experiment.regime
            regimes.append(
                _row(
                    labels[case],
                    regime.firing,
                    100 * regime.attrition,
                    100 * regime.volatility,
                    point.firing_hours,
                    point.jobs,
                    point.weekly_hours,
                )
            )

    return {
        "parameters": _parameters(data.parameters),
        "adoption": "".join(adoption),
        "savings": "".join(savings),
        "regimes": "".join(regimes),
        "matched": "".join(
            _row(
                f"{q:.4f}",
                m.retained_hours,
                m.demand_jobs,
                m.ai_jobs,
                m.demand_hours,
                m.ai_hours,
                digits=3,
            )
            for q, m in data.matched
        ),
        "matched_delay": "".join(
            _row(
                f"{q:.4f}",
                m.retained_hours,
                m.demand_loss,
                m.ai_loss,
                digits=3,
            )
            for q, m in data.matched
        ),
        "retention": "".join(
            _row(_price(c.price), *(100 * v for v in (*c.initial, *c.quarter, *c.year)), digits=4)
            for c in data.commitments
        ),
        "floor": "".join(
            _row(
                _price(f.price),
                *(
                    100 * v
                    for v in (
                        *f.fixed,
                        *f.fixed_change,
                        *f.quarter_change,
                        f.attrition,
                        f.attrition_change,
                    )
                ),
                digits=4,
            )
            for f in data.floors
        ),
        "costs": "".join(
            _row(
                f"{c.power:g}",
                c.curvature,
                100 * c.fixed_cost,
                c.outcome.retained_hours,
                c.outcome.jobs,
                c.outcome.weekly_hours,
                c.outcome.job_share,
            )
            for c in data.costs
        ),
        "initial": "".join(
            _row(
                f"{week:g}",
                x.price,
                x.output_gain,
                x.jobs,
                x.weekly_hours,
                x.shorter / week,
                digits=3,
            )
            for week, x in data.initial
        ),
        "nonces": "".join(
            _row(
                f"{v.curvature:.2f} & {v.price:.2f}",
                v.outcome.a_f,
                v.outcome.xi_f,
                v.outcome.xi_h,
                v.outcome.a_h,
                100 * v.outcome.jobs,
                v.outcome.weekly_hours,
                digits=5,
            )
            for v in data.nonces
        ),
        "sensitivity": "".join(
            _row(
                f"{v.firing:.2f}",
                v.power,
                v.substitution,
                v.outcome.jobs,
                v.outcome.weekly_hours,
                v.outcome.saved,
                v.outcome.shorter,
                v.outcome.job_share,
            )
            for v in data.sensitivity
        ),
        "joint": "".join(
            _row(f"{factor:.2f}", x.target_jobs, x.jobs, x.weekly_hours, x.total_hours)
            for factor, x in data.joint
        ),
    }

import pytest

from ai_labor.experiments import historical


def test_published_bb_comparisons() -> None:
    rows = historical.replicate_bb()
    assert len(rows) == 52
    for row in rows:
        assert row.gap_pp == pytest.approx(100 * (row.new / row.base - 1) - row.bb_pct)
    assert rows[-1].pct == pytest.approx(2.28525, abs=1e-5)


def test_orders_are_filled_under_each_pay_rule() -> None:
    orders = historical.order_shocks()
    assert len(orders) == 40
    for scenario in orders:
        assert scenario.jobs_ratio * scenario.productive_hours_ratio == pytest.approx(0.8)
        assert scenario.paid_hours_ratio >= scenario.productive_hours_ratio
        assert scenario.payroll_ratio == pytest.approx(
            scenario.jobs_ratio * scenario.paid_hours_ratio
        )
    contracts = historical.contract_shocks()
    assert len(contracts) == 64
    for contract in contracts:
        assert contract.jobs_ratio * contract.productive_hours == pytest.approx(0.8)
        assert contract.attendance >= contract.productive_hours
    monitoring = historical.monitoring_shocks()
    assert len(monitoring) == 40
    for audit in monitoring:
        assert audit.jobs_ratio * audit.productive_hours == pytest.approx(0.8)
        assert audit.ic_slack >= -1e-12
        assert audit.worker_rent >= -1e-12


def test_job_shocks_stay_inside_the_band() -> None:
    rows = historical.job_shocks()
    assert len(rows) == 60
    for row in rows:
        assert (
            row.hire_n_over_target * row.target_ratio
            <= row.jobs_ratio
            <= row.fire_n_over_target * row.target_ratio
        )
        assert row.total_hours_ratio == pytest.approx(row.jobs_ratio * row.weekly_hours / 40)
    assert rows[-1].jobs_ratio == pytest.approx(1.271942017, abs=1e-9)

import pytest

from ai_labor.models.monitoring import Monitoring, incentive_contract


def test_verification_releases_worker_but_preserves_pay_floor() -> None:
    audit = Monitoring("onsite", 0, 0.11)
    onsite = incentive_contract(audit, 0.3, 0.6, 0.1)
    remote = Monitoring("remote", audit.detection(onsite.wage_kink), 0)
    asynchronous = incentive_contract(remote, 0.3, 0.6, 0.1)
    assert onsite.min_attendance == pytest.approx(0.941916692, abs=1e-9)
    assert asynchronous.min_attendance == 0
    assert asynchronous.wage_kink == pytest.approx(onsite.wage_kink)
    with pytest.raises(ValueError):
        incentive_contract(Monitoring("none", 0, 0), 0.3, 0.6, 0.1)

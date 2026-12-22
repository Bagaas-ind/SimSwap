import pytest

from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import EventType, Subscriber, VerificationPolicy


@pytest.fixture
def subscriber() -> Subscriber:
    return Subscriber(
        subscriber_id="SUB-001",
        display_name="Test Subscriber",
        phone_number="+00000000001",
        active_sim_id="SIM-A",
        identity_verified=True,
    )


def test_strong_policy_rejects_failed_identity_check(subscriber: Subscriber) -> None:
    lab = LocalSimSwapLab(subscriber)

    approved = lab.request_sim_change("SIM-B", VerificationPolicy.STRONG, False)

    assert approved is False
    assert lab.subscriber.active_sim_id == "SIM-A"
    assert lab.events[-1].event_type is EventType.SIM_CHANGE_REJECTED


def test_strong_policy_approves_verified_request(subscriber: Subscriber) -> None:
    lab = LocalSimSwapLab(subscriber)

    approved = lab.request_sim_change("SIM-B", VerificationPolicy.STRONG, True)

    assert approved is True
    assert lab.subscriber.active_sim_id == "SIM-B"
    assert lab.events[-1].event_type is EventType.SIM_CHANGE_APPROVED


def test_synthetic_phone_number_is_enforced() -> None:
    with pytest.raises(ValueError, match="synthetic"):
        Subscriber("SUB-002", "Invalid", "+628123456789", "SIM-A")


def test_empty_or_same_replacement_sim_is_rejected(subscriber: Subscriber) -> None:
    lab = LocalSimSwapLab(subscriber)
    with pytest.raises(ValueError):
        lab.request_sim_change("", VerificationPolicy.WEAK, True)
    with pytest.raises(ValueError):
        lab.request_sim_change("SIM-A", VerificationPolicy.WEAK, True)

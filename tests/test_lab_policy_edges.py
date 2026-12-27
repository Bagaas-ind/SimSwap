import pytest

from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import EventType, Subscriber, VerificationPolicy


@pytest.fixture
def subscriber() -> Subscriber:
    return Subscriber(
        subscriber_id="SUB-EDGE",
        display_name="Synthetic Test",
        phone_number="+00000000042",
        active_sim_id="SIM-OLD",
        identity_verified=False,
    )


def test_weak_policy_still_requires_identity_check(subscriber: Subscriber) -> None:
    lab = LocalSimSwapLab(subscriber)

    assert lab.request_sim_change("SIM-NEW", VerificationPolicy.WEAK, False) is False
    assert lab.subscriber.active_sim_id == "SIM-OLD"
    assert lab.events[-1].event_type is EventType.SIM_CHANGE_REJECTED


def test_strong_policy_rejects_unverified_subscriber_even_if_check_passes(
    subscriber: Subscriber,
) -> None:
    lab = LocalSimSwapLab(subscriber)

    assert lab.request_sim_change("SIM-NEW", VerificationPolicy.STRONG, True) is False
    assert lab.subscriber.active_sim_id == "SIM-OLD"


def test_approved_change_records_request_then_approval(subscriber: Subscriber) -> None:
    verified = Subscriber(
        subscriber.subscriber_id,
        subscriber.display_name,
        subscriber.phone_number,
        subscriber.active_sim_id,
        identity_verified=True,
    )
    lab = LocalSimSwapLab(verified)

    assert lab.request_sim_change("SIM-NEW", VerificationPolicy.STRONG, True) is True
    assert [event.event_type for event in lab.events] == [
        EventType.SIM_CHANGE_REQUESTED,
        EventType.SIM_CHANGE_APPROVED,
    ]


def test_invalid_change_does_not_append_an_event(subscriber: Subscriber) -> None:
    lab = LocalSimSwapLab(subscriber)

    with pytest.raises(ValueError):
        lab.request_sim_change(" ", VerificationPolicy.WEAK, True)

    assert lab.events == []

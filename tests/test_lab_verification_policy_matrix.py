import pytest

from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import EventType, Subscriber, VerificationPolicy


@pytest.mark.parametrize(
    ("policy", "identity_verified", "identity_check", "expected"),
    [
        (VerificationPolicy.WEAK, False, True, True),
        (VerificationPolicy.STRONG, False, True, False),
        (VerificationPolicy.STRONG, True, True, True),
        (VerificationPolicy.WEAK, True, False, False),
    ],
)
def test_local_verification_policy_controls_assignment(
    policy, identity_verified, identity_check, expected
) -> None:
    subscriber = Subscriber(
        "SUB-MATRIX", "Synthetic User", "+00000000093", "SIM-A", identity_verified
    )
    lab = LocalSimSwapLab(subscriber)

    assert lab.request_sim_change("SIM-B", policy, identity_check) is expected
    assert (lab.subscriber.active_sim_id == "SIM-B") is expected
    assert lab.events[0].event_type is EventType.SIM_CHANGE_REQUESTED
    assert lab.events[-1].event_type is (
        EventType.SIM_CHANGE_APPROVED if expected else EventType.SIM_CHANGE_REJECTED
    )

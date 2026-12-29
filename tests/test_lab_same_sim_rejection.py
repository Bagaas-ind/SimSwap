import pytest

from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import Subscriber, VerificationPolicy


def test_requesting_the_current_sim_is_rejected_without_events() -> None:
    subscriber = Subscriber("SUB-SAME", "Synthetic User", "+00000000092", "SIM-A", True)
    lab = LocalSimSwapLab(subscriber)

    with pytest.raises(ValueError, match="must differ"):
        lab.request_sim_change(" SIM-A ", VerificationPolicy.STRONG, True)

    assert lab.subscriber.active_sim_id == "SIM-A"
    assert lab.events == []

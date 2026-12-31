import pytest

from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import Subscriber, VerificationPolicy


@pytest.mark.parametrize("replacement", ["SIM/../../x", "SIM A", "SIM\\B", "x" * 33])
def test_replacement_sim_identifier_must_be_safe_text(replacement: str) -> None:
    subscriber = Subscriber("SUB-1", "Synthetic User", "+00000000001", "SIM-A", True)
    lab = LocalSimSwapLab(subscriber)

    with pytest.raises(ValueError, match="unsupported characters"):
        lab.request_sim_change(replacement, VerificationPolicy.WEAK, True)

    assert lab.subscriber.active_sim_id == "SIM-A"
    assert lab.events == []

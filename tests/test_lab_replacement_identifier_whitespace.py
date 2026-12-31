from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import Subscriber, VerificationPolicy


def test_valid_replacement_sim_identifier_is_trimmed():
    subscriber = Subscriber("SUB-2", "Synthetic User", "+00000000002", "SIM-A", True)
    lab = LocalSimSwapLab(subscriber)

    assert lab.request_sim_change("  SIM-B  ", VerificationPolicy.STRONG, True) is True
    assert lab.subscriber.active_sim_id == "SIM-B"

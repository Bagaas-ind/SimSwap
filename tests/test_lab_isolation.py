from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import Subscriber, VerificationPolicy


def make_subscriber() -> Subscriber:
    return Subscriber("SUB-ISO", "Synthetic User", "+00000000077", "SIM-A", True)


def test_each_lab_owns_its_event_history() -> None:
    first = LocalSimSwapLab(make_subscriber())
    second = LocalSimSwapLab(make_subscriber())

    first.request_sim_change("SIM-B", VerificationPolicy.STRONG, True)

    assert len(first.events) == 2
    assert second.events == []
    assert second.subscriber.active_sim_id == "SIM-A"


def test_lab_does_not_mutate_the_original_frozen_subscriber() -> None:
    original = make_subscriber()
    lab = LocalSimSwapLab(original)

    lab.request_sim_change("SIM-B", VerificationPolicy.STRONG, True)

    assert original.active_sim_id == "SIM-A"
    assert lab.subscriber.active_sim_id == "SIM-B"

import pytest

from simswaplab.lab import LocalSimSwapLab
from simswaplab.models import Subscriber, VerificationPolicy


@pytest.fixture
def lab() -> LocalSimSwapLab:
    subscriber = Subscriber("SUB-VALID", "Synthetic User", "+00000000091", "SIM-A", True)
    return LocalSimSwapLab(subscriber)


def test_replacement_identifier_is_trimmed_before_assignment(lab: LocalSimSwapLab) -> None:
    assert lab.request_sim_change("  SIM-B  ", VerificationPolicy.STRONG, True) is True
    assert lab.subscriber.active_sim_id == "SIM-B"


@pytest.mark.parametrize("value", [" ", "", None, 42])
def test_invalid_replacement_identifier_is_rejected_without_events(
    lab: LocalSimSwapLab, value: object
) -> None:
    with pytest.raises(ValueError):
        lab.request_sim_change(value, VerificationPolicy.WEAK, True)  # type: ignore[arg-type]
    assert lab.events == []


def test_unsupported_policy_is_rejected_without_events(lab: LocalSimSwapLab) -> None:
    with pytest.raises(ValueError, match="VerificationPolicy"):
        lab.request_sim_change("SIM-B", "strong", True)  # type: ignore[arg-type]
    assert lab.events == []


def test_non_boolean_identity_result_is_rejected_without_events(lab: LocalSimSwapLab) -> None:
    with pytest.raises(ValueError, match="boolean"):
        lab.request_sim_change("SIM-B", VerificationPolicy.STRONG, 1)  # type: ignore[arg-type]
    assert lab.events == []

from datetime import UTC, datetime, timedelta

import pytest

from simswaplab.models import EventType
from simswaplab.otp import OtpSimulator, OtpStatus


def test_otp_can_be_verified_only_once() -> None:
    simulator = OtpSimulator("SUB-001", code_factory=lambda: "123456")
    challenge_id, code = simulator.issue()

    assert simulator.verify(challenge_id, code) is True
    assert simulator.verify(challenge_id, code) is False
    assert simulator.get_challenge(challenge_id).status is OtpStatus.VERIFIED
    assert simulator.events[-1].event_type is EventType.OTP_VERIFIED


def test_expired_otp_is_rejected() -> None:
    current = datetime(2026, 12, 22, 12, 0, tzinfo=UTC)
    simulator = OtpSimulator(
        "SUB-001",
        ttl_seconds=30,
        clock=lambda: current,
        code_factory=lambda: "123456",
    )
    challenge_id, code = simulator.issue()
    current += timedelta(seconds=31)

    assert simulator.verify(challenge_id, code) is False
    assert simulator.get_challenge(challenge_id).status is OtpStatus.EXPIRED
    assert simulator.events[-1].event_type is EventType.OTP_EXPIRED


def test_attempt_limit_locks_challenge() -> None:
    simulator = OtpSimulator(
        "SUB-001",
        max_attempts=3,
        code_factory=lambda: "123456",
    )
    challenge_id, _ = simulator.issue()

    assert simulator.verify(challenge_id, "000000") is False
    assert simulator.verify(challenge_id, "000000") is False
    assert simulator.verify(challenge_id, "000000") is False
    assert simulator.get_challenge(challenge_id).status is OtpStatus.LOCKED
    assert simulator.verify(challenge_id, "123456") is False


def test_unknown_challenge_is_rejected() -> None:
    simulator = OtpSimulator("SUB-001")

    with pytest.raises(ValueError, match="Unknown"):
        simulator.verify("missing", "123456")


@pytest.mark.parametrize(
    ("ttl_seconds", "max_attempts"),
    [(0, 3), (30, 0), (-1, 3), (30, -1)],
)
def test_invalid_configuration_is_rejected(
    ttl_seconds: int,
    max_attempts: int,
) -> None:
    with pytest.raises(ValueError):
        OtpSimulator("SUB-001", ttl_seconds=ttl_seconds, max_attempts=max_attempts)

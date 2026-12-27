from dataclasses import FrozenInstanceError
from datetime import UTC, datetime

import pytest

from simswaplab.models import EventType, LabEvent, Subscriber


def test_subscriber_rejects_blank_identifiers() -> None:
    with pytest.raises(ValueError, match="required"):
        Subscriber(" ", "Test", "+00000000001", "SIM-A")


def test_subscriber_rejects_blank_active_sim_identifier() -> None:
    with pytest.raises(ValueError, match="active SIM"):
        Subscriber("SUB-1", "Test", "+00000000001", " ")


def test_subscriber_accepts_only_synthetic_phone_prefix() -> None:
    with pytest.raises(ValueError, match="synthetic"):
        Subscriber("SUB-1", "Test", "+628123456789", "SIM-A")


def test_lab_event_defaults_to_timezone_aware_timestamp_and_unique_id() -> None:
    first = LabEvent(EventType.OTP_ISSUED, "SUB-1", "Dummy OTP issued")
    second = LabEvent(EventType.OTP_ISSUED, "SUB-1", "Dummy OTP issued")

    assert first.timestamp.tzinfo is not None
    assert first.timestamp.utcoffset().total_seconds() == 0
    assert first.event_id != second.event_id


def test_lab_event_is_immutable() -> None:
    event = LabEvent(
        EventType.OTP_FAILED,
        "SUB-1",
        "Dummy verification failed",
        timestamp=datetime(2026, 1, 1, tzinfo=UTC),
    )

    with pytest.raises(FrozenInstanceError):
        event.details = "changed"

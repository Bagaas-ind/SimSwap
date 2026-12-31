from datetime import UTC, datetime

import pytest

from simswaplab.models import EventType, LabEvent


def test_event_rejects_unsupported_event_type() -> None:
    with pytest.raises(ValueError, match="EventType"):
        LabEvent("otp_issued", "SUB-1", "Dummy event")  # type: ignore[arg-type]


@pytest.mark.parametrize("subscriber_id", ["", " ", None])
def test_event_requires_subscriber_identifier(subscriber_id: object) -> None:
    with pytest.raises(ValueError, match="subscriber"):
        LabEvent(EventType.OTP_ISSUED, subscriber_id, "Dummy event")  # type: ignore[arg-type]


def test_event_requires_timezone_aware_timestamp() -> None:
    with pytest.raises(ValueError, match="timezone-aware"):
        LabEvent(
            EventType.OTP_ISSUED,
            "SUB-1",
            "Dummy event",
            timestamp=datetime(2026, 1, 1),
        )


def test_event_accepts_utc_timestamp() -> None:
    event = LabEvent(
        EventType.OTP_ISSUED,
        "SUB-1",
        "Dummy event",
        timestamp=datetime(2026, 1, 1, tzinfo=UTC),
    )
    assert event.timestamp.utcoffset().total_seconds() == 0

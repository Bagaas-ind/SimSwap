"""Typed data models used by the local simulation."""

import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4


class VerificationPolicy(StrEnum):
    WEAK = "weak"
    STRONG = "strong"


class EventType(StrEnum):
    SIM_CHANGE_REQUESTED = "sim_change_requested"
    SIM_CHANGE_APPROVED = "sim_change_approved"
    SIM_CHANGE_REJECTED = "sim_change_rejected"
    OTP_ISSUED = "otp_issued"
    OTP_VERIFIED = "otp_verified"
    OTP_FAILED = "otp_failed"
    SESSION_CREATED = "session_created"
    DEVICE_CHANGED = "device_changed"


@dataclass(frozen=True, slots=True)
class Subscriber:
    subscriber_id: str
    display_name: str
    phone_number: str
    active_sim_id: str
    identity_verified: bool = False

    def __post_init__(self) -> None:
        for field_name, value in (
            ("subscriber_id", self.subscriber_id),
            ("display_name", self.display_name),
            ("active_sim_id", self.active_sim_id),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name.replace('_', ' ').title()} is required.")

        if not isinstance(self.phone_number, str) or not re.fullmatch(r"\+000\d{8,12}", self.phone_number):
            raise ValueError("Only well-formed synthetic +000 phone numbers are allowed.")

        if not isinstance(self.identity_verified, bool):
            raise ValueError("Identity verification state must be a boolean.")


@dataclass(frozen=True, slots=True)
class LabEvent:
    event_type: EventType
    subscriber_id: str
    details: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    event_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self) -> None:
        if not isinstance(self.event_type, EventType):
            raise ValueError("Event type must be a supported EventType.")
        if not isinstance(self.subscriber_id, str) or not self.subscriber_id.strip():
            raise ValueError("Event subscriber identifier is required.")
        if not isinstance(self.details, str) or not self.details.strip():
            raise ValueError("Event details are required.")
        if not isinstance(self.timestamp, datetime) or self.timestamp.tzinfo is None:
            raise ValueError("Event timestamp must be timezone-aware.")
        if not isinstance(self.event_id, str) or not self.event_id.strip():
            raise ValueError("Event identifier is required.")

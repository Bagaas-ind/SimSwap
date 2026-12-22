"""Typed data models used by the local simulation."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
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
    OTP_EXPIRED = "otp_expired"
    OTP_LOCKED = "otp_locked"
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
        if not self.subscriber_id.strip() or not self.display_name.strip():
            raise ValueError("Subscriber ID and display name are required.")
        if not self.phone_number.startswith("+000"):
            raise ValueError("Only synthetic +000 phone numbers are allowed.")
        if not self.active_sim_id.strip():
            raise ValueError("An active SIM identifier is required.")


@dataclass(frozen=True, slots=True)
class LabEvent:
    event_type: EventType
    subscriber_id: str
    details: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(UTC))
    event_id: str = field(default_factory=lambda: str(uuid4()))

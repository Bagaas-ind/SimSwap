"""Local-only OTP lifecycle simulation; no SMS or network delivery is performed."""

from __future__ import annotations

import hashlib
import hmac
import secrets
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from enum import StrEnum
from collections.abc import Callable
from uuid import uuid4

from simswaplab.models import EventType, LabEvent


class OtpStatus(StrEnum):
    ACTIVE = "active"
    VERIFIED = "verified"
    EXPIRED = "expired"
    LOCKED = "locked"


@dataclass(slots=True)
class OtpChallenge:
    challenge_id: str
    subscriber_id: str
    code_digest: str
    created_at: datetime
    expires_at: datetime
    attempts: int = 0
    status: OtpStatus = OtpStatus.ACTIVE


class OtpSimulator:
    """Issues and verifies dummy OTPs entirely in local process memory."""

    def __init__(
        self,
        subscriber_id: str,
        ttl_seconds: int = 120,
        max_attempts: int = 3,
        clock: Callable[[], datetime] | None = None,
        code_factory: Callable[[], str] | None = None,
    ) -> None:
        if not subscriber_id.strip():
            raise ValueError("Subscriber ID is required.")
        if ttl_seconds <= 0:
            raise ValueError("OTP lifetime must be greater than zero.")
        if max_attempts <= 0:
            raise ValueError("Maximum attempts must be greater than zero.")

        self.subscriber_id = subscriber_id
        self.ttl_seconds = ttl_seconds
        self.max_attempts = max_attempts
        self._clock = clock or (lambda: datetime.now(UTC))
        self._code_factory = code_factory or (
            lambda: f"{secrets.randbelow(1_000_000):06d}"
        )
        self._challenges: dict[str, OtpChallenge] = {}
        self.events: list[LabEvent] = []

    def issue(self) -> tuple[str, str]:
        """Create a dummy challenge and return its ID plus display-only demo code."""
        code = self._code_factory()
        if len(code) != 6 or not code.isascii() or not code.isdigit():
            raise ValueError("The simulated OTP must contain exactly six digits.")

        now = self._clock()
        challenge_id = str(uuid4())
        challenge = OtpChallenge(
            challenge_id=challenge_id,
            subscriber_id=self.subscriber_id,
            code_digest=self._digest(code),
            created_at=now,
            expires_at=now + timedelta(seconds=self.ttl_seconds),
        )
        self._challenges[challenge_id] = challenge
        self.events.append(
            LabEvent(EventType.OTP_ISSUED, self.subscriber_id, "Dummy OTP challenge issued.")
        )
        return challenge_id, code

    def verify(self, challenge_id: str, candidate: str) -> bool:
        """Verify a dummy code once, enforcing expiry and an attempt limit."""
        challenge = self._challenges.get(challenge_id)
        if challenge is None:
            raise ValueError("Unknown OTP challenge.")

        if challenge.status is not OtpStatus.ACTIVE:
            return False

        if self._clock() >= challenge.expires_at:
            challenge.status = OtpStatus.EXPIRED
            self.events.append(
                LabEvent(EventType.OTP_EXPIRED, self.subscriber_id, "OTP challenge expired.")
            )
            return False

        if hmac.compare_digest(challenge.code_digest, self._digest(candidate)):
            challenge.status = OtpStatus.VERIFIED
            self.events.append(
                LabEvent(EventType.OTP_VERIFIED, self.subscriber_id, "Dummy OTP verified.")
            )
            return True

        challenge.attempts += 1
        self.events.append(
            LabEvent(EventType.OTP_FAILED, self.subscriber_id, "Dummy OTP verification failed.")
        )
        if challenge.attempts >= self.max_attempts:
            challenge.status = OtpStatus.LOCKED
            self.events.append(
                LabEvent(EventType.OTP_LOCKED, self.subscriber_id, "OTP challenge locked.")
            )
        return False

    def get_challenge(self, challenge_id: str) -> OtpChallenge:
        """Return challenge metadata without exposing the original OTP."""
        try:
            return self._challenges[challenge_id]
        except KeyError as exc:
            raise ValueError("Unknown OTP challenge.") from exc

    @staticmethod
    def _digest(code: str) -> str:
        return hashlib.sha256(code.encode("utf-8")).hexdigest()

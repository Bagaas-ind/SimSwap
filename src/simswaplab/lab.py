"""Local-only SIM assignment simulation. No carrier or network integration exists."""

import re
from dataclasses import replace

from simswaplab.models import EventType, LabEvent, Subscriber, VerificationPolicy


class LocalSimSwapLab:
    """Models SIM reassignment for fictional subscribers in process memory."""

    def __init__(self, subscriber: Subscriber) -> None:
        self.subscriber = subscriber
        self.events: list[LabEvent] = []

    def request_sim_change(
        self,
        replacement_sim_id: str,
        policy: VerificationPolicy,
        identity_check_passed: bool,
    ) -> bool:
        if not isinstance(replacement_sim_id, str) or not replacement_sim_id.strip():
            raise ValueError("Replacement SIM identifier cannot be empty.")
        replacement_sim_id = replacement_sim_id.strip()
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,32}", replacement_sim_id):
            raise ValueError("Replacement SIM identifier contains unsupported characters or is too long.")
        if replacement_sim_id == self.subscriber.active_sim_id:
            raise ValueError("Replacement SIM must differ from the active SIM.")
        if not isinstance(policy, VerificationPolicy):
            raise ValueError("Verification policy must be a supported VerificationPolicy.")
        if not isinstance(identity_check_passed, bool):
            raise ValueError("Identity check result must be a boolean.")

        self.events.append(
            LabEvent(
                EventType.SIM_CHANGE_REQUESTED,
                self.subscriber.subscriber_id,
                f"Local request for replacement SIM {replacement_sim_id}.",
            )
        )

        approved = identity_check_passed
        if policy is VerificationPolicy.STRONG:
            approved = approved and self.subscriber.identity_verified

        if not approved:
            self.events.append(
                LabEvent(
                    EventType.SIM_CHANGE_REJECTED,
                    self.subscriber.subscriber_id,
                    f"Request rejected under {policy.value} verification policy.",
                )
            )
            return False

        self.subscriber = replace(self.subscriber, active_sim_id=replacement_sim_id)
        self.events.append(
            LabEvent(
                EventType.SIM_CHANGE_APPROVED,
                self.subscriber.subscriber_id,
                f"Local SIM assignment changed to {replacement_sim_id}.",
            )
        )
        return True

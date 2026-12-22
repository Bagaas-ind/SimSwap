"""Local-only SIM assignment simulation. No carrier or network integration exists."""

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
        if not replacement_sim_id.strip():
            raise ValueError("Replacement SIM identifier cannot be empty.")
        if replacement_sim_id == self.subscriber.active_sim_id:
            raise ValueError("Replacement SIM must differ from the active SIM.")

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

# Local lab scenario guide

SimSwapLab is a defensive teaching simulator. Run scenarios only with fictional subscribers, synthetic phone identifiers, dummy OTPs, and local application state.

## Scenario 1: SIM replacement policy

Purpose: compare weak and strong identity-verification policy outcomes.

- Create a fictional subscriber using the lab's synthetic identifier format.
- Request a replacement SIM.
- Run the scenario with identity verification failed.
- Repeat with the required identity checks passed.
- Compare the resulting SIM assignment and event log.

Expected learning: a replacement request must not be treated as proof of identity.

## Scenario 2: OTP lifecycle

Purpose: demonstrate expiry, attempt limits, and replay prevention.

- Issue a locally generated dummy challenge.
- Submit an incorrect code.
- Submit the correct code before expiry.
- Attempt to reuse the same code.
- Inspect event types and final challenge status.

Expected learning: OTPs should be short-lived, attempt-limited, and single-use. Never send these demo codes to a real phone or account.

## Scenario 3: Session trust decisions

Purpose: model how a fictional application responds to a device or SIM-state change.

- Create a fake local account and device identity.
- Establish a local session.
- Simulate a risk signal in the lab state.
- Review whether the policy asks for re-verification or revokes the simulated session.
- Confirm that only the fictional session is affected.

## Scenario 4: Detection and reporting

Purpose: turn lab events into defensive findings.

- Generate a sequence containing a SIM change, OTP failures, and a new-device event.
- Review the detection output and risk rationale.
- Record mitigations such as stronger identity checks, session revocation, and user notification.

## Non-goals

The lab does not connect to carriers, send or intercept SMS, access real phone numbers, collect real OTPs, or interact with WhatsApp or other messaging services. It is not an account-takeover tool.
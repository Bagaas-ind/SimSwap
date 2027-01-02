# SimSwapLab threat model

## Purpose
SimSwapLab is a local training tool for understanding defensive controls around fictional subscriber identity changes, one-time passwords, and application sessions.

## In scope
- Synthetic subscriber records and reserved demonstration phone values.
- Locally generated dummy OTP values.
- Expiry, attempt limits, replay prevention, and event logging.
- Simulated policy decisions and defensive recommendations.

## Explicitly out of scope
- Carrier APIs, SIM provisioning, real SMS sending or interception.
- Real phone-number ownership checks or identity verification.
- WhatsApp, messaging-platform, or third-party account access.
- Credential collection, OTP harvesting, or account takeover.

## Assets and risks
The main assets are local scenario state and synthetic event records. Risks include a learner mistaking a simulation for a real carrier test, accidentally entering real personal data, or treating a successful scenario as evidence of production security.

## Mitigations
- Keep examples fictional and local-only.
- Label dummy codes and simulated outcomes clearly.
- Do not add network integrations that contact carriers or messaging platforms.
- Document that passing a lab scenario is not a production security certification.

## Safe lab review checklist

Before accepting a new scenario, confirm that it:
- Uses synthetic identities and non-routable demonstration values.
- Generates and verifies OTP values entirely inside the local process.
- Enforces expiry and attempt limits without exposing real credentials.
- Produces deterministic, clearly labelled simulation events.
- Has tests for rejected inputs as well as the expected successful path.

A scenario must remain useful for defensive learning without sending messages, contacting carrier systems, or interacting with real accounts.
# SimSwapLab

A local, Python-based telecom security lab for understanding SIM-swap risk, OTP lifecycle weaknesses, account-session exposure, and defensive detection.

> **Safety boundary:** SimSwapLab is a controlled training simulator. It uses fictional identities, synthetic phone numbers, locally generated OTPs, and an in-memory lab state. It does not connect to mobile carriers, send or intercept SMS, access real accounts, or interact with WhatsApp or other messaging platforms.

## What it will cover

- **SIM swap scenarios** — model a fictional subscriber's SIM assignment and verify how a weak or strong identity-check policy changes the outcome.
- **OTP lifecycle** — generate dummy codes locally, enforce expiry and attempt limits, and demonstrate replay prevention.
- **Account session lab** — model sessions for a fictional application and show how a simulated number reassignment can affect trust decisions.
- **Detection engine** — flag unusual SIM changes, OTP failures, device changes, and suspicious session events.
- **Security reports** — summarize scenario events, risk findings, and defensive recommendations.

## Quick start

Requires Python 3.12 or newer.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
simswap --help
simswap lab
```

On macOS/Linux, activate the environment with `source .venv/bin/activate`.

## Project status

**Early development — foundation phase.** Interfaces and scenarios may change. No production carrier or account integrations are planned.

## Principles

1. Local-only simulation and synthetic data.
2. Explicit authorization for any future test environment.
3. No real SMS interception, carrier provisioning, OTP harvesting, or account takeover.
4. Defensive learning, auditability, and clear remediation guidance.

## License

MIT

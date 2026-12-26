# Defensive scenario catalog

All scenarios use fictional identities and local state. No SMS is sent and no external account is contacted.

| Scenario | Weak control demonstrated | Defensive lesson |
| --- | --- | --- |
| Strong identity check rejects a change | Policy requires verification | Deny reassignment when verification fails |
| OTP expires | Code remains valid too long in a weak design | Enforce a short, explicit expiry |
| Too many OTP attempts | Unlimited guessing | Apply attempt limits and cooldowns |
| OTP replay | A previously accepted code is reused | Mark a code consumed after successful verification |
| Repeated resend requests | Unbounded code generation | Rate-limit resend operations |
| Session trust after number change | Existing sessions remain trusted without review | Re-evaluate sessions after a high-risk identity event |
| Audit trail review | Events are missing or ambiguous | Record timestamped decisions without storing secrets |

A scenario should report the simulated event, the policy decision, and a remediation note. Never use real phone numbers, real OTPs, or live accounts in this lab.

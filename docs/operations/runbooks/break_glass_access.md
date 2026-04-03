# Runbook: break-glass access

## Purpose
Provide a controlled emergency access path with audit trail.

## Preconditions
- Break-glass role exists in AWS and is excluded from day-to-day use.
- MFA required.
- CloudTrail enabled.

## Procedure (high level)
1. Declare incident and obtain approval (two-person rule).
2. Assume break-glass role for the minimum time necessary.
3. Perform the minimal action to restore service.
4. Revoke/expire access.
5. Document actions and attach CloudTrail evidence.

## Post-incident
- Rotate any credentials touched.
- File a postmortem and add preventive controls.


# Incident response playbook

## Roles (minimal)
- Incident commander (IC)
- Primary responder
- Comms lead

## Steps
1. Declare incident (SEV) and assign IC.
2. Stabilize service (stop the bleed): throttles, bounds, rollback if needed.
3. Diagnose: check logs/traces/metrics; identify dependency bottleneck.
4. Mitigate: apply smallest safe change.
5. Communicate status.
6. Close incident with summary and next steps.

## Rollback triggers (starter)
- sustained 5xx > 1% over 5m after deploy
- p95 latency doubles vs baseline
- sustained Bedrock throttling errors


# Game day plan

## Goal
Practice incident response under realistic failure scenarios.

## Drills (starter)
1. Bedrock throttling simulation (in staging): confirm mitigations and rollback triggers.
2. OpenSearch latency spike: confirm fallback behavior and alerts.
3. Traffic burst over throttles: confirm 429 behavior and dependency protection.
4. Log volume spike: confirm retention and verbosity controls.
5. Bad deploy: exercise canary + rollback.

## Success criteria
- Time to mitigation < 15 minutes for SEV2 class incidents.
- Clear comms and clean postmortem.


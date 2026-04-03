# Canary and rollback playbook

## Pre-release checks
- CI green (lint/types/tests/smoke)
- Terraform plan reviewed
- SLO dashboard reviewed

## Canary (starter)
- 5% for 15m, then 25% for 30m, then 100%

## Rollback steps
1. Re-deploy last known good artifact.
2. Revert infra changes if needed.
3. Confirm SLO signals stabilized.


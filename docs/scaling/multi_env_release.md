# Multi-environment release safety

See: `docs/environment_promotion.md`.

## Principles
- Promote the same change set across environments.
- Require approvals for staging/prod applies.
- Keep backend keys separate per environment.

## Drift checks
- Run `terraform plan` against each environment backend regularly.
- Keep env-specific tfvars minimal and reviewed.


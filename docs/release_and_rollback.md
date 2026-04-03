# Release strategy and rollback (minimal)

## Promotion
- Promote infra changes by code (Terraform) per environment.
- Promote app changes via immutable artifacts (Lambda zip) per environment.

## Rollback
- Roll back by re-deploying last known good artifact + Terraform state.
- Keep config changes environment-scoped and versioned.

## Future
- Canary releases via alias + weighted traffic.
- Feature flags for risky behavior changes.


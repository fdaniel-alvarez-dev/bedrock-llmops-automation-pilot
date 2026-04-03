# Environments (dev/staging/prod)

This repo keeps a single Terraform root in `infra/terraform/` and uses env-specific:
- variable files: `infra/terraform/envs/{dev,staging,prod}.tfvars.example`
- backend configs: `infra/terraform/envs/{dev,staging,prod}.backend.hcl.example`

## Recommended promotion strategy
1. Apply in `dev` from main branch after PR review.
2. Promote the same change set to `staging` with a manual approval gate.
3. Promote to `prod` only after smoke checks and a rollback plan.

## Remote state
Bootstrap remote state first using `infra/terraform/bootstrap/` (S3 + DynamoDB locking).
Then configure the backend in the Terraform root using the `*.backend.hcl` files.


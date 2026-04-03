# Environment promotion (dev -> staging -> prod)

## Goals
- Prevent environment drift.
- Keep changes reviewable and reproducible.
- Enable safe rollback.

## Strategy
- Use the same Terraform root with env-specific backend keys and tfvars.
- Promote by code: merge to main, then apply to `dev`, then `staging`, then `prod` with approvals.

## Suggested CI/CD shape (high level)
1. CI on PR: lint + types + tests + smoke + terraform fmt/validate.
2. Deploy workflow (manual): choose environment, run `terraform plan`, require approval, then `terraform apply`.

## Rollback
- Infra: `terraform apply` previous revision (or revert commit).
- App: redeploy last known good artifact.


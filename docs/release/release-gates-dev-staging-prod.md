# Release gates (dev/staging/prod)

## Dev
- Automated: lint, types, unit/integration/e2e, smoke, terraform validate
- Manual: none (peer review via PR)
- Rollback: revert commit + redeploy

## Staging
- Automated: all dev checks + load test (if applicable)
- Manual: approval gate for Terraform apply
- Observability: dashboards reviewed, alarms present
- Cost: confirm bounds unchanged or explicitly approved
- Rollback: canary rollback playbook

## Prod
- Automated: all staging checks
- Manual: security + platform approval for model/throttle/retention changes
- Freeze conditions: SEV incidents active or error budget burn high
- Rollback: immediate redeploy last known good + revert infra changes


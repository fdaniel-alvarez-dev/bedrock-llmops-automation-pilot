# Launch readiness checklist

## Architecture and infrastructure
- [ ] Terraform bootstrap validated
- [ ] Backend configs exist for envs

## Application behavior
- [ ] Smoke tests pass
- [ ] Guardrails enforced

## Bedrock readiness
- [ ] Model IDs configured per env
- [ ] Throttling plan documented

## OpenSearch readiness
- [ ] Retrieval strategy documented

## Security
- [ ] Secret scanning gate enabled
- [ ] Remote state encrypted + TLS-only

## Observability
- [ ] Correlation IDs present
- [ ] Ops pack complete

## Incident readiness
- [ ] Runbooks reviewed
- [ ] Severity matrix agreed

## Cost controls
- [ ] Bounds reviewed
- [ ] Cost runbooks reviewed

## Rollback plan
- [ ] Canary + rollback playbook reviewed


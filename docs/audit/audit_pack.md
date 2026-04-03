# Audit pack (Phase 8)

## ASSUMPTIONS
- This repo is a pilot scaffold; AWS integrations are intentionally minimal.
- Local-mode runs without AWS access.
- Production deployments must supply IAM, networking, and secrets via Terraform and account controls.

## Security architecture summary
- Public entry: API Gateway -> `query` Lambda
- Ingestion entry: S3 -> `ingestion` Lambda (AWS mode)
- Dependencies: Bedrock, OpenSearch Serverless, CloudWatch, X-Ray, KMS
- Trust boundaries: see `docs/security_decisions.md`

## Asset inventory (repo)
- App code: `src/bedrock_llmops_automation_pilot/`
- Infra: `infra/terraform/`
- Docs/runbooks: `docs/`
- Fixtures: `fixtures/`

## Control mapping (high level)
| Control | Evidence in repo |
|---|---|
| No secrets in code | `.gitignore`, `SECURITY.md` |
| Input validation | `src/bedrock_llmops_automation_pilot/api/request_models.py` |
| Guardrails (bounds) | `src/bedrock_llmops_automation_pilot/config.py`, `docs/guardrails.md` |
| No internal error leakage | `src/bedrock_llmops_automation_pilot/lambda_handlers/query_handler.py` |
| Trace/correlation IDs | `src/bedrock_llmops_automation_pilot/observability/tracing.py` |
| Remote state security | `infra/terraform/bootstrap/main.tf` |
| Log retention defined | `infra/terraform/modules/observability/main.tf` |
| TLS-only state bucket | `infra/terraform/bootstrap/main.tf` |
| CI quality gates | `.github/workflows/ci.yml` |

## Open risks / accepted risks (pilot)
- Bedrock/OpenSearch AWS clients are scaffolds; real retry/timeouts must be tuned in AWS.
- AuthN/AuthZ for public API is not enforced in this scaffold (must be added for production).

## Evidence checklist
See `docs/audit/evidence_checklist.md`.


# Audit evidence checklist (repo)

- IAM least privilege:
  - Terraform IAM module exists and scopes Bedrock/S3 where possible: `infra/terraform/modules/iam/main.tf`
- KMS and encryption:
  - Remote state uses KMS and bucket policy denies insecure transport: `infra/terraform/bootstrap/main.tf`
  - S3 docs bucket supports KMS encryption: `infra/terraform/modules/s3_docs/main.tf`
- Secrets not hardcoded:
  - `.gitignore` blocks `.env` and common key formats: `.gitignore`
  - `SECURITY.md` documents reporting and rules
- Logging and retention:
  - Structured JSON logging: `src/bedrock_llmops_automation_pilot/observability/logging.py`
  - Log retention via Terraform: `infra/terraform/modules/observability/main.tf`
- Guardrails:
  - `MAX_QUESTION_CHARS`, `MAX_DOC_CHARS`, `MAX_TOP_K`: `src/bedrock_llmops_automation_pilot/config.py`
- CI/CD gates:
  - lint/types/tests/smoke/terraform validate: `.github/workflows/ci.yml`
- Operational governance:
  - Incident runbooks: `docs/operations/runbooks/`


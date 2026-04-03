# Runbook: KMS key rotation

## Scope
- Terraform remote state KMS key
- Application KMS keys

## Strategy
- Prefer AWS-managed rotation where possible (`enable_key_rotation=true`).
- For keys without managed rotation, create a new key and re-encrypt data gradually.

## Evidence
- Terraform code for keys: `infra/terraform/bootstrap/main.tf`, `infra/terraform/modules/kms/main.tf`


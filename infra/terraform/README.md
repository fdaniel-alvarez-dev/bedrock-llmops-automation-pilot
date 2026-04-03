# Terraform scaffold

This folder is a production-minded scaffold for a Bedrock RAG pilot:
- reusable modules in `modules/`
- a bootstrap stack for remote state in `bootstrap/`

This repo focuses on local-mode Python tests; infra is intentionally minimal and meant to be extended.

## Remote state bootstrap

Bootstrap creates:
- an S3 bucket for state (versioned, encrypted)
- a DynamoDB table for locking
- a KMS key for state encryption

Then configure the Terraform root backend using `infra/terraform/envs/*.backend.hcl.example`.

## Environments

See `infra/terraform/envs/README.md` for the suggested dev/staging/prod promotion approach.

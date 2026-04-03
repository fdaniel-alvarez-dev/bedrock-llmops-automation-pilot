# API Gateway scaling notes

## Implemented in this repo (Terraform)
- HTTP API stage throttling (`throttling_rate_limit`, `throttling_burst_limit`).
- Access log group wiring (destination ARN passed from observability module).

See:
- `infra/terraform/modules/api_gateway/main.tf`
- `infra/terraform/variables.tf`

## Defaults (conservative)
- Rate limit: 10 req/s
- Burst limit: 20 req

Tune per environment; do not start with unlimited.

## CORS and validation
This repo keeps the local-mode contract stable. In AWS:
- add request validation at the integration/handler layer (already exists in code)
- configure safe CORS only when you have a real browser client


# Overload controls and backpressure

## Implemented controls
- API throttling (API Gateway stage) via Terraform variables.
- Lambda reserved concurrency (Terraform variable) for backpressure.
- App bounds: `MAX_TOP_K`, question/document char limits.

## Operational notes
- When throttling increases: reduce rate limits or add capacity, then investigate traffic source.
- When timeouts increase: inspect dependency latency (Bedrock, OpenSearch) and reduce prompt/retrieval sizes.


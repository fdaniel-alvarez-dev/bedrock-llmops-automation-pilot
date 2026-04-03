# Runbook: request flood / retry storm

## Symptoms
- API Gateway 429 spikes
- Lambda throttles spike
- downstream latency increases

## Actions
1. Tighten API Gateway throttles.
2. Reduce Lambda reserved concurrency to protect Bedrock/OpenSearch.
3. Confirm retries are bounded (avoid retry loops).
4. Roll back if triggered by deploy.


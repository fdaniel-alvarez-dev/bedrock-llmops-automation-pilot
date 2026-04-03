# Runbook: Bedrock throttling

## Symptoms
- Throttling exceptions (AWS)
- p95 generation_ms spikes

## Actions
- Reduce traffic (API throttles)
- Reduce prompt size (top_k, chunk sizes)
- Request quota increase / choose alternative model for the env


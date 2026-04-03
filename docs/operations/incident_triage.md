# Incident triage guide

## First 5 minutes
1. Identify environment (dev/staging/prod).
2. Check p95 latency and 5xx rate.
3. Check throttling (API Gateway 429, Lambda throttles).
4. Check dependency health (Bedrock/OpenSearch).
5. If correlated with a release, prepare rollback.

## Mitigations (safe)
- Reduce API rate limits temporarily.
- Reduce `MAX_TOP_K` and prompt/document bounds.
- Reduce reserved concurrency to protect dependencies (or increase if the Lambda is the bottleneck).
- Roll back to last known good.


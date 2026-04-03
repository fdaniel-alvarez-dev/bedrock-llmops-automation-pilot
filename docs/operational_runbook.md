# Operational runbook (minimal)

## Local smoke

```bash
make smoke
```

## Common failures
- `BadRequest invalid json body`: client sent invalid JSON (check payload).
- `top_k must be <= MAX_TOP_K`: reduce `top_k` or raise the env bound (do this carefully).
- `Insufficient context`: ingestion not done or retrieval returned no matches.

## On-call checklist (AWS)
- Check API Gateway 4xx/5xx and latency dashboards.
- Check Lambda logs with `request_id` / `correlation_id`.
- Verify Bedrock model availability/quotas.
- Verify OpenSearch Serverless collection health and access policy.
- If throttling spikes, reduce traffic and/or tune stage throttles / Lambda concurrency.


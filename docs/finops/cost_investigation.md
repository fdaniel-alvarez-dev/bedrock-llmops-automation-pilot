# Cost investigation guide

## Fast signals (app-level)
- `usage.prompt_chars`, `usage.context_chars`, `usage.sources_count`
- request volume + error rate + throttling

## First actions to reduce spend safely
1. Reduce `MAX_TOP_K` (limits retrieval context growth).
2. Reduce API Gateway throttling rate/burst.
3. Reduce reserved concurrency to protect dependencies.
4. Review chunk size/overlap defaults for ingestion.

## When to escalate
- sustained growth in request volume
- sudden increases in prompt/context size
- Bedrock throttling + latency spikes


# Bedrock throughput and resilience

## Primary risks
- Throttling from model quotas
- Latency variance under load

## Implemented signals (code)
- Query response includes timings (`embedding_ms`, `search_ms`, `generation_ms`, `total_ms`).
- Query response includes usage proxies (`prompt_chars`, `context_chars`, `sources_count`).

## What to do if Bedrock is the bottleneck
1. Reduce prompt and retrieval size (lower `MAX_TOP_K`, chunk sizes).
2. Apply stronger API throttles temporarily.
3. Use canary rollout and watch 5xx, latency, throttling.
4. Request quota increases and/or choose alternative model IDs by environment.


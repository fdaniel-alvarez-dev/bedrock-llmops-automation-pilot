# Cache strategy

## Summary
Do not add Redis by default for the pilot. Prefer simpler caching first.

## Safe cache candidates
- Local mode: reuse vector store on disk (`LOCAL_VECTOR_STORE_PATH`).
- Config reads: environment variables are already cached by process.

## When Redis becomes justified
- Strong repeat-query patterns with high Bedrock cost
- Multi-tenant traffic with strict latency targets
- Stable, non-personalized retrieval results with bounded TTL

## Guardrails
- Never cache secrets
- Avoid caching personalized/sensitive content blindly
- Define TTLs explicitly


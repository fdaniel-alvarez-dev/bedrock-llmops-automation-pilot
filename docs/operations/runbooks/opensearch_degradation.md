# Runbook: OpenSearch degradation

## Symptoms
- search_ms increases
- empty retrieval results increase

## Actions
- Reduce `top_k` default
- Add metadata filtering
- If sustained, degrade: return fallback answer (already implemented when empty)


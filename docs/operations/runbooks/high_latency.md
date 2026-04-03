# Runbook: high latency

## Symptoms
- p95 latency > SLO target
- timeout-like failures

## Checks
- Bedrock generation latency (check timings in responses)
- OpenSearch retrieval latency (search_ms)
- Lambda duration and throttles

## Actions
- Reduce `MAX_TOP_K`
- Increase API throttling strictness
- If caused by release, roll back


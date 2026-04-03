# Failure testing (lightweight)

## What we simulate in-repo
- Invalid JSON bodies
- Oversized questions/documents (guardrails)
- Empty retrieval fallback (no generation)

## Top 5 drills before high-traffic launch
1. Force retrieval to return empty results; confirm controlled fallback and no Bedrock call.
2. Simulate Bedrock throttling (in AWS) and confirm alarms + rollback triggers.
3. Increase traffic above API throttles; confirm 429 behavior and no downstream melt.
4. Introduce OpenSearch latency spikes; confirm p95 latency alarms and mitigation steps.
5. Validate rollout/rollback steps from docs with a real staging environment.


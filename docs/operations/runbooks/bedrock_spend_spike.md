# Runbook: Bedrock spend spike

## Symptoms
- Unexpected increase in Bedrock costs (account-side)
- `usage.prompt_chars` increases
- request volume increases

## Immediate mitigations
1. Reduce API Gateway throttling (rate/burst) to stabilize.
2. Reduce `MAX_TOP_K` and question/prompt bounds.
3. If associated with a release, roll back.

## Follow-up
- Identify top callers (requires auth/tenant metadata in production).
- Evaluate caching and prompt/retrieval tuning.


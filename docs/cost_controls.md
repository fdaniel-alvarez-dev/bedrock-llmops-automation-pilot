# Cost controls (pragmatic)

Exact Bedrock token billing is not always available in-code, so we use pragmatic signals:
- `question_chars`, `prompt_chars`, `context_chars`, `sources_count`
- guardrail rejections (`MAX_QUESTION_CHARS`, `MAX_DOC_CHARS`, `MAX_TOP_K`)

## How to use this
- Track distributions of `prompt_chars` and `sources_count` to spot runaway retrieval/prompt growth.
- Alert on sudden changes in request volume or prompt sizes.
- Keep environment tags consistent for cost allocation (`project`, `env`, `owner`).

## Future (AWS)
- Emit CloudWatch metrics for request volume, p95 latency, 5xx, and usage signals.
- Add AWS Budgets alerts per environment.


# Cost controls (scaling)

See also: `docs/cost_controls.md`.

## Implemented controls
- Guardrails: `MAX_QUESTION_CHARS`, `MAX_DOC_CHARS`, `MAX_TOP_K`
- Cost proxies emitted in responses/logs: `prompt_chars`, `context_chars`, `sources_count`

## Practical thresholds (starter)
- Alert if p95 `prompt_chars` grows by > 2x week-over-week
- Alert if sustained request volume exceeds peak assumptions


# OpenSearch scaling (vector retrieval)

## Retrieval strategy under load
- Keep `top_k` bounded (`MAX_TOP_K`) and default low.
- Prefer metadata filtering when possible to avoid overly broad searches.
- Treat empty retrieval as a controlled fallback (no model generation).

## Defensive patterns
- Reject oversized queries (already bounded by `MAX_QUESTION_CHARS`).
- Avoid unbounded prompt growth (track `prompt_chars`).


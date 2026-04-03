# RAG quality validation

This plan is designed for a small team to run pragmatically.

## Areas
### Ingestion correctness
- Verify parsing and chunking produce sensible chunk sizes.
- Validate chunk count > 0 for representative docs.

### Retrieval relevance
- For a small golden set, check that top-k includes the expected document_key.
- Track regressions when changing chunking, embeddings model, or index settings.

### Grounding and hallucination reduction
- Ensure answers cite `[SRC N]` when using facts.
- Ensure empty retrieval returns controlled fallback (no free-form generation).

## Golden question set (starter)
- 10-20 questions tied to known fixtures/runbooks.

## Scoring (starter)
- Relevance: 0/1 (expected source present)
- Grounding: 0/1 (citations present)
- Helpfulness: 1-5 (human review)

## Evidence
- Unit tests for prompt builder and fallback.
- Manual review notes for the golden set.


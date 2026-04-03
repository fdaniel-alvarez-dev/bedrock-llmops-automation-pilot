# Resilience and failure handling

## Principles
- Fail fast on invalid inputs.
- Avoid retry storms (retry only bounded and with backoff).
- Prefer predictable fallbacks over long timeouts.

## Implemented behavior
- Query: if retrieval returns no sources, return a controlled fallback without generation.
- 500 responses never include raw exception messages.

## Future (AWS)
- Add explicit timeouts/retries to Bedrock/OpenSearch clients.
- Add DLQ for async ingestion (SQS) once ingestion becomes event-driven in AWS.


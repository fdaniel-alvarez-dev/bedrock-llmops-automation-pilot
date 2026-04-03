# Service dependencies

## Runtime dependencies (AWS)
- API Gateway (public entry)
- Lambda (query + ingestion)
- Bedrock (embeddings + generation)
- OpenSearch Serverless (vector retrieval)
- S3 (documents)
- CloudWatch Logs/Metrics/Alarms
- X-Ray (tracing)

## Failure modes (common)
- Bedrock throttling/latency -> p95 increases, 5xx spikes
- OpenSearch latency -> retrieval time spikes, empty results
- Lambda throttling -> 429/5xx, backlog


# Security decisions (initial hardening)

## Trust boundaries
- Public entry: API Gateway -> `query` Lambda.
- Ingestion entry: S3 event -> `ingestion` Lambda.
- Data plane: Bedrock (embeddings + generation) and OpenSearch Serverless (vector search).

## Secrets and configuration
- No secrets are committed; local dev uses `.env` (ignored by git).
- In AWS, secrets should live in Secrets Manager or SSM Parameter Store and be injected as env vars at deploy time.

## IAM (principles)
- Least privilege per Lambda role.
- Separate permissions by capability (logs/X-Ray, S3 read, Bedrock invoke, OpenSearch).
- Prefer scoped ARNs where available; when service limitations require broader resources, document and monitor.

## Encryption
- S3 documents encrypted at rest (SSE-KMS recommended for prod).
- CloudWatch log groups have retention configured; encrypt logs with KMS where required by policy.

## Abuse protection
- API throttling at API Gateway stage.
- Lambda reserved concurrency for backpressure.
- Application-level bounds: request size, `top_k`, question/document length.


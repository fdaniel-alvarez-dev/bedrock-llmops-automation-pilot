# IAM access matrix (starter)

This is a human-readable summary; Terraform is the source of truth.

## Runtime roles
### Query Lambda role
Needs:
- CloudWatch Logs write
- X-Ray write
- Bedrock `InvokeModel` scoped to embedding + generation models
- OpenSearch Serverless access (future: scope to collection)

### Ingestion Lambda role
Needs:
- CloudWatch Logs write
- X-Ray write
- S3 read on documents bucket
- Bedrock embeddings invoke
- OpenSearch upsert permissions (future)

## Deploy roles (CI/CD)
Deploy roles should be separate from runtime roles and tightly scoped to Terraform apply.


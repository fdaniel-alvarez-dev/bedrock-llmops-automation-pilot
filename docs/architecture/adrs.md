# Architecture decision records (ADR pack)

## ADR-001: Serverless-first pilot
- Decision: start with API Gateway + Lambda for pilot speed
- Context: reduce ops overhead while validating value
- Chosen: serverless
- Alternatives: ECS/EKS first
- Consequences: bounded execution time; concurrency planning required

## ADR-002: S3 as source documents
- Decision: S3 is the source-of-truth store for documents
- Alternatives: EFS, DB, git-backed store
- Consequences: event-driven ingestion; lifecycle policies needed

## ADR-003: Bedrock for embeddings + generation
- Decision: use Bedrock as managed model plane
- Consequences: quotas/throttling; model governance required

## ADR-004: OpenSearch Serverless for vector store
- Decision: managed vector retrieval
- Consequences: policy + access tuning; query cost awareness

## ADR-005: Terraform for IaC
- Decision: Terraform for repeatable env promotion
- Consequences: remote state governance required

## ADR-006: Promotion strategy
- Decision: promote by code dev->staging->prod
- Consequences: manual approvals for risky changes

## ADR-007: When ECS/EKS is justified
- Decision: migrate heavy ingestion/batch workloads when Lambda limits are hit


# Service catalog and ownership

## Ownership model (starter)
- Owning team: Platform / LLMOps
- On-call: Platform rotation
- Escalation: Security (for security incidents), FinOps (for cost anomalies)

## Inventory
| Component | Purpose | Tier | Dependencies | Primary runbook | Escalation |
|---|---|---:|---|---|---|
| API Gateway | Public query entry | 1 | Lambda query | `docs/operations/runbooks/high_latency.md` | Platform |
| Lambda query | RAG orchestration | 1 | Bedrock, OpenSearch | `docs/operations/runbooks/high_latency.md` | Platform |
| Lambda ingestion | Index updates | 2 | S3, Bedrock, OpenSearch | `docs/operations/runbooks/ingestion_backlog.md` | Platform |
| S3 docs bucket | Source documents | 2 | KMS | `docs/operations/runbooks/ingestion_backlog.md` | Platform |
| Bedrock embeddings | query/doc embeddings | 1 | quotas | `docs/operations/runbooks/bedrock_throttling.md` | Platform |
| Bedrock generation | answer generation | 1 | quotas | `docs/operations/runbooks/bedrock_throttling.md` | Platform |
| OpenSearch Serverless | vector retrieval | 1 | access policy | `docs/operations/runbooks/opensearch_degradation.md` | Platform |
| IAM/KMS | authZ + encryption | 0 | account policy | `docs/operations/runbooks/security_and_governance_incident.md` | Security |
| CloudWatch/X-Ray | observability | 1 | log retention | `docs/operations/runbooks/log_cost_explosion.md` | Platform |
| Terraform state backend | IaC state | 0 | S3+DDB | `docs/operations/runbooks/security_and_governance_incident.md` | Platform |
| CI/CD | build/test/deploy | 1 | GitHub | `docs/environment_promotion.md` | Platform |

## Change risk notes
- Model ID changes are high cost/behavior risk.
- Throttling/concurrency changes are high availability risk.
- KMS/IAM changes are high blast radius risk.


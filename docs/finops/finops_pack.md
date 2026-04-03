# FinOps pack (Phase 9)

## Top cost drivers (likely)
| Component | Cost driver | Notes |
|---|---|---|
| Bedrock generation | prompt size + max tokens + request volume | dominant cost risk under scale |
| Bedrock embeddings | ingestion volume + chunking | ingestion bursts increase spend |
| OpenSearch Serverless | query volume + top-k + index size | retrieval tuning matters |
| CloudWatch Logs | log volume + retention | structured logs + retention controls |
| Lambda | duration + memory + concurrency | usually secondary vs Bedrock |

## Cost-control summary (implemented)
| Control | Where | Why it matters |
|---|---|---|
| Bounds (`MAX_*`, `MAX_TOP_K`) | `src/.../config.py` + handler validation | prevents runaway prompts/retrieval |
| Usage proxies (`prompt_chars`, `context_chars`) | query response + logs | cost visibility per request |
| Throttling | API Gateway stage terraform | protects Bedrock/OpenSearch from flood |
| Log retention | terraform observability module | prevents accidental infinite retention |
| Cost allocation tags | terraform root locals | attribute spend by env/owner/system |

## Environment spend posture (recommended)
- `dev`: strict throttles, low defaults, short retention.
- `staging`: moderate throttles, production-like behavior, short-to-medium retention.
- `prod`: tuned throttles, canary rollout, medium retention with governance requirements.

## Open risks / accepted tradeoffs (pilot)
- Exact token billing is not emitted in-code; we rely on proxies.
- Budgets and dashboards are documented but not provisioned here (account-side ownership).

## If traffic doubles (next optimizations)
1. Add bounded retries/backoff in AWS clients (Bedrock/OpenSearch).
2. Add caching for safe repeated retrieval paths (only with strict TTL and data classification).
3. Consider async ingestion via SQS + DLQ to smooth spikes.
4. Tune chunk sizes and retrieval filtering to reduce `context_chars`.


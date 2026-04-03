# SLOs and capacity (high-traffic readiness)

This document captures conservative initial SLOs and traffic assumptions for scaling discussions and go-live readiness.

## Target SLOs (query path)
- Availability: 99.5% monthly (2xx + controlled 4xx; exclude invalid requests)
- Latency:
  - p50: 1.0s
  - p95: 3.0s
- Error rate (5xx): < 0.5% rolling 5m
- Throttling:
  - API Gateway 429: < 1% rolling 5m (investigate if sustained)

## Target SLOs (ingestion path)
- Successful processing of ingestion events: 99% monthly
- Ingestion completion time (doc -> indexed):
  - p95: < 5 minutes (pilot baseline; depends on eventing design)

## Cost proxy SLOs (query path)
Exact token billing may not be available in-code, so we use proxies:
- p95 `prompt_chars`: keep < 20k chars
- p95 `sources_count`: keep <= `MAX_TOP_K`

## Traffic assumptions
- Normal load: 5 RPS sustained
- Peak load: 20 RPS sustained for 15 minutes
- Burst: 50 RPS for 60 seconds (expect some 429 + controlled degradation)

## Likely bottlenecks (by component)
### API Gateway
- Stage throttling (rate/burst) and downstream integration latency.

### Lambda (query)
- Reserved concurrency too low causes throttling/queueing.
- Memory too low causes slow JSON parsing and higher cold start impact.

### Bedrock
- Model throughput/quotas: throttling (429/ThrottlingException) is a first-order risk.
- Latency variance under load.

### OpenSearch Serverless
- Query latency under load, especially with large `top_k` and poor metadata hygiene.

### S3 ingestion events
- Bursty events can overwhelm ingestion compute if not decoupled (SQS/EventBridge).

## Risk table
| Risk | Probability | Impact | Mitigation | Owner |
|---|---:|---:|---|---|
| Bedrock throttling | Med | High | Bounds (`MAX_TOP_K`, size limits), retries/backoff, canary rollout | Platform |
| Retrieval latency spikes | Med | High | Keep top-k low, filter hygiene, cache where safe, alarms | Platform |
| Cost runaway | Med | High | Usage proxies + alarms, rate shaping, budgets | Platform/FinOps |
| Retry storm | Low | High | Bounded retries only, backoff+jitter, circuit-break notes | Platform |
| Env drift | Med | Med | Promotion by code, backend isolation, drift checks | Platform |


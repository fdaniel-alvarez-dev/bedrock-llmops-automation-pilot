# Initial SLOs (pilot -> production baseline)

These targets are intended to be realistic for a serverless pilot and to guide alarms/dashboards.

## Query endpoint
- Availability: 99.5% monthly (2xx + controlled 4xx excluded)
- Latency (p95): < 3s (end-to-end)
- Error rate (5xx): < 0.5% rolling 5m

## Ingestion
- Availability: 99% monthly for successful processing of S3 events
- Backlog: if queueing is introduced, alert on sustained backlog growth

## Signals
- Latency broken down: embedding, retrieval, generation, total
- Count of retrieved chunks (`top_k`)
- Request sizes (chars) and guardrail rejections


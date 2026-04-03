# SLIs, SLOs, and error budget

This document ties user-visible behavior to operational targets.

## Query SLIs
- Availability: % of requests returning 2xx (exclude invalid requests)
- Latency: p50/p95 total request duration
- Error rate: % 5xx
- Throttling: % 429

## Query SLOs (starter)
- Availability: 99.5% monthly
- p95 latency: < 3s
- 5xx rate: < 0.5% rolling 5m
- 429 rate: < 1% rolling 5m sustained triggers investigation

## Ingestion SLIs/SLOs (starter)
- Success rate: 99% monthly
- Completion time: p95 < 5 minutes (AWS mode; depends on eventing)

## Error budget policy (starter)
- If error budget burn is high, stop feature rollouts and focus on stability.
- For SEV incidents, require postmortem + tracked corrective actions.


# Async decoupling (when and why)

## Recommendation (pilot -> scale)
Introduce async decoupling only when ingestion bursts or heavy processing threaten availability.

## Smallest useful change (future)
- S3 -> EventBridge -> SQS -> ingestion Lambda (with DLQ)

## Why
- Smooth spikes (backpressure)
- DLQ for poison messages
- Easier operational control over throughput


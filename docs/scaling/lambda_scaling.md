# Lambda scaling notes

## Focus areas
- Reserved concurrency: use it as backpressure (avoid melting dependencies).
- Memory: tune based on p95 latency and cold start impact.
- Timeouts: explicitly set and keep bounded; prefer controlled fallbacks.

## Implemented in this repo (Terraform)
- `reserved_concurrent_executions` in `modules/lambda_function`.
- X-Ray tracing enabled in the Lambda resource (scaffold).

## When to stay on Lambda vs ECS
Stay on Lambda when:
- traffic is bursty and workloads are short-lived
- operational overhead must remain low

Consider ECS/EKS for:
- heavy ingestion/index build tasks
- long-running batch pipelines
- complex networking and large dependency trees


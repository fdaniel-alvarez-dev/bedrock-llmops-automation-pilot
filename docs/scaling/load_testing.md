# Load testing

## Tooling
This repo includes a `k6` script (no runtime dependency for unit tests). Install `k6` locally to run it.

## Scenarios
- normal load
- burst load
- sustained peak

## Run (local example)
1. Ingest fixtures:

```bash
make run-local-ingest
```

2. Run k6 (requires `k6` installed):

```bash
k6 run loadtest/k6/query.js
```

## Signals to watch
- p95 latency
- 5xx rate
- response `timings.total_ms`
- response `usage.prompt_chars`


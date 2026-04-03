# Demo script

## Ingestion demo (local)
```bash
make run-local-ingest
```

## Query demo (local)
```bash
make run-local-query
```

## Failure-handling demo
- Invalid JSON: send malformed body to handler
- Empty retrieval: run query before ingest

## Observability demo
- Show response timings and usage proxies (`usage.prompt_chars`).

## Rollback readiness talking points
- Canary + rollback playbook exists in ops docs.


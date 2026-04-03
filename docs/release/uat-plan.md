# UAT plan

## Scope
- Basic ingestion and query workflows
- Failure-handling behavior
- Observability visibility

## Entry criteria
- CI green
- `make smoke` green
- Ops pack validated

## User journeys (starter)
1. Ingest a runbook fixture and query it.
2. Query with empty retrieval and observe fallback.
3. Trigger invalid JSON and observe controlled 400.

## Exit criteria
- No SEV1/SEV2 defects open
- Demo script can be executed end-to-end


# Alert matrix

Each critical alert must map to an action and a runbook.

| Signal | Threshold (starter) | Severity | Action | Runbook |
|---|---|---:|---|---|
| Query p95 latency | > 3s for 10m | SEV2 | mitigate + check deps | `docs/operations/runbooks/high_latency.md` |
| Query 5xx rate | > 1% for 5m | SEV2 | rollback if release-related | `docs/operations/incidents/incident_response_playbook.md` |
| API 429 throttles | sustained > 1% | SEV3 | tune throttles, protect deps | `docs/operations/runbooks/capacity_triage_and_backpressure.md` |
| Bedrock throttling | sustained | SEV2 | reduce traffic + request quotas | `docs/operations/runbooks/bedrock_throttling.md` |
| OpenSearch degradation | search_ms spikes | SEV2 | reduce top-k, filter | `docs/operations/runbooks/opensearch_degradation.md` |
| Log spend spike | unusual increase | SEV3 | reduce verbosity/retention | `docs/operations/runbooks/log_cost_explosion.md` |
| Suspected secret exposure | any | SEV1 | contain, rotate, preserve evidence | `docs/operations/runbooks/security_and_governance_incident.md` |


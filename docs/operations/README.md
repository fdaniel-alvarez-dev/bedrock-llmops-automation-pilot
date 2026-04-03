# Operations — Bedrock RAG Pilot

This folder contains the operational excellence pack: ownership, SLOs, alerting strategy, runbooks, incident response, deployment safety, and drills.

## Quickstart (on-call)
1. Identify environment (dev/staging/prod).
2. Check p95 latency and 5xx rate.
3. Check throttling (API Gateway 429, Lambda throttles).
4. Check dependencies (Bedrock, OpenSearch).
5. If correlated with a release, follow rollback playbook.

## Key documents
- Service catalog: `docs/operations/service_catalog.md`
- SLI/SLO + error budget: `docs/operations/sli_slo_error_budget.md`
- Alert matrix: `docs/operations/alert_matrix.md`
- Incident severity: `docs/operations/incidents/incident_severity_matrix.md`
- Incident response: `docs/operations/incidents/incident_response_playbook.md`
- Comms templates: `docs/operations/incidents/customer_communication_templates.md`
- Canary/rollback: `docs/operations/deployments/canary_and_rollback_playbook.md`
- Game day plan: `docs/operations/game_days/game_day_plan.md`
- On-call handover: `docs/operations/oncall/oncall_handover_checklist.md`
- Postmortems: `docs/operations/postmortems/postmortem_template.md`

## Runbooks
Runbooks live in `docs/operations/runbooks/`.

## Validation
Local validation script: `python3 scripts/ops/validate_ops_pack.py`

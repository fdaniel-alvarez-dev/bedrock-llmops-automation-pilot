# Acceptance criteria matrix

Owner defaults in this pack:
- Platform: Platform/LLMOps engineering
- Security: Security team
- FinOps: FinOps/Cost governance

| Area | Capability | Acceptance criterion | Environment(s) | Owner | Evidence required | Pass/fail rule | Notes |
|---|---|---|---|---|---|---|---|
| API | Query endpoint | Request returns controlled JSON response shape | dev | Platform | `make smoke` output + pytest | Pass if schema keys exist and status < 500 | Local-mode supports this today |
| API | Throttling | Throttling configured and documented | dev/staging/prod | Platform | Terraform validate + docs | Pass if `apigw_throttling_*` set and stage exists | See `infra/terraform/modules/api_gateway/` |
| Ingestion | Local ingestion | Fixture ingestion produces chunks > 0 | dev (local) | Platform | `make run-local-ingest` | Pass if chunks_written > 0 | |
| Retrieval | Grounded answers | Response contains `sources` and grounded prompt format is used | dev | Platform | pytest `test_prompt_builder_unit` | Pass if sources present when retrieval returns hits | |
| Fallback | Empty retrieval | Empty retrieval returns controlled fallback without generation | dev | Platform | pytest `test_retrieval_service_unit` | Pass if fallback string returned and sources empty | |
| Observability | Correlation | Correlation/request IDs extracted | dev | Platform | pytest `test_observability_unit` | Pass if headers parsed correctly | |
| Security | No secret leakage | No `.env` or keys committed | all | Platform/Security | `.gitignore`, gitleaks CI | Pass if gitleaks gate exists and `.env` ignored | |
| Audit | Evidence pack | Audit pack exists and references evidence | all | Platform | `docs/audit/*` | Pass if files exist and are linked from README | |
| Operations | Ops pack | Ops docs exist and validate | all | Platform | `make ops-validate` | Pass if script returns 0 | |
| FinOps | Tagging | Required tag keys are injected | all | Platform/FinOps | Terraform code review + validate | Pass if `common_tags` includes required keys | |
| Release | Promotion gates | Gates documented for dev/staging/prod | all | Platform | `docs/release/release-gates-dev-staging-prod.md` | Pass if gates specify automated/manual checks | |
| Handoff | Ownership | Ownership model and known issues exist | all | Platform | `docs/handoff/*` | Pass if files exist and are consistent | |


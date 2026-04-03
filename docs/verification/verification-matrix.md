# Verification matrix

Statuses: `done`, `partial`, `pending`.

## Functional checks
| Requirement | Validation method | Test type | Owner | Evidence artifact | Status | Release gate |
|---|---|---|---|---|---|---|
| Query returns JSON shape | `make smoke` | e2e | Platform | `scripts/smoke.py` | done | staging/prod |
| Ingestion creates chunks | local ingest | integration | Platform | `scripts/run_local_ingest.py` | done | dev/staging |
| Guardrails enforce bounds | unit tests | unit | Platform | `tests/test_guardrails_unit.py` | done | all |

## Non-functional checks
| Requirement | Validation method | Test type | Owner | Evidence artifact | Status | Release gate |
|---|---|---|---|---|---|---|
| Latency p95 target | load test in staging | perf | Platform | `docs/scaling/load_testing.md` | partial | prod |
| Throttling behavior | burst test | perf | Platform | `docs/scaling/api_gateway_scaling.md` | partial | prod |

## Security checks
| Requirement | Validation method | Test type | Owner | Evidence artifact | Status | Release gate |
|---|---|---|---|---|---|---|
| Secrets not committed | gitleaks | CI gate | Security/Platform | `.github/workflows/ci.yml` | done | all |
| State bucket security | terraform validate + review | IaC | Platform | `infra/terraform/bootstrap/main.tf` | done | all |

## Operational checks
| Requirement | Validation method | Test type | Owner | Evidence artifact | Status | Release gate |
|---|---|---|---|---|---|---|
| Ops pack complete | `make ops-validate` | doc check | Platform | `scripts/ops/validate_ops_pack.py` | done | all |
| Runbooks exist | doc check | doc | Platform | `docs/operations/runbooks/` | done | all |

## FinOps checks
| Requirement | Validation method | Test type | Owner | Evidence artifact | Status | Release gate |
|---|---|---|---|---|---|---|
| Cost allocation tags | terraform validate + review | IaC | Platform/FinOps | `infra/terraform/main.tf` | done | staging/prod |
| Cost response levers | docs + bounds | doc | Platform/FinOps | `docs/finops/*` | done | prod |


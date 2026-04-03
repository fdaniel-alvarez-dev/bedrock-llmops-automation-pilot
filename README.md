# bedrock-llmops-automation-pilot

Scaffold mínimo (pero realista) para un piloto RAG alineado a la arquitectura de `prompt01` y el pack de scaffold de `prompt03`.

## Propósito
Construir una base **segura, testeable y extensible** para un asistente interno tipo RAG:
- **Ingestion pipeline**: documentos → chunking → embeddings → vector store
- **Query pipeline**: pregunta → embedding → top-k → prompt con contexto → generación → respuesta con fuentes/citas

Este repo incluye un **modo local** (sin AWS) para poder correr pruebas unitarias, de integración y end-to-end.

## Resumen de arquitectura (objetivo AWS)
- API Gateway expone el endpoint público
- Lambda `query` orquesta RAG (embed → retrieve → prompt → generate)
- S3 guarda documentos y dispara eventos de ingestión
- Lambda `ingestion` procesa y actualiza el índice vectorial
- Bedrock provee embeddings y el modelo generativo
- OpenSearch Serverless actúa como vector store
- Observabilidad con CloudWatch Logs/Metrics/Alarms + X-Ray
- IaC con Terraform y promoción dev/staging/prod

## Requisitos

- Python `>=3.12`

## Variables de entorno
Ver `.env.example`. Variables principales:
- `LOCAL_MODE`: `1` para modo local (sin AWS)
- `LOCAL_VECTOR_STORE_PATH`: ruta para persistir el store local
- `AWS_REGION`
- `BEDROCK_EMBED_MODEL_ID`
- `BEDROCK_GENERATION_MODEL_ID`
- `MAX_CHUNK_SIZE`, `CHUNK_OVERLAP`, `TOP_K_RESULTS`
- `LOG_LEVEL`, `XRAY_ENABLED`

## Instalación (dev)

```bash
python3 -m pip install -e ".[dev]"
```

## Smoke tests (local)

```bash
make run-local-ingest
make run-local-query
make smoke
```

## Pruebas

```bash
pytest -m "unit or integration or e2e"
```

## CLI local (demo)

```bash
python3 -m bedrock_llmops_automation_pilot.cli ingest --doc-id doc1 --text "Runbook: reiniciar servicio X..."
python3 -m bedrock_llmops_automation_pilot.cli ask --question "¿Cómo reinicio el servicio X?"
```

## Terraform (scaffold)
El layout vive en `infra/terraform/` e incluye:
- `bootstrap/`: estado remoto (S3 + DynamoDB locking)
- `modules/`: módulos reutilizables (algunos como scaffold)
- `envs/dev|staging|prod`: roots por ambiente

Validación local (si tienes Terraform instalado):

```bash
make terraform-validate
```

## Operación (logs y tracing)
- Logging estructurado JSON en `src/bedrock_llmops_automation_pilot/observability/logging.py`
- Correlation IDs y headers de X-Ray extraídos en `src/bedrock_llmops_automation_pilot/observability/tracing.py`

## Hardening (fase 6)
- Seguridad: `docs/security_decisions.md`
- Guardrails: `docs/guardrails.md`
- SLOs: `docs/slo.md`
- Costos: `docs/cost_controls.md`
- Resiliencia: `docs/resilience.md`
- Overload/backpressure: `docs/overload_controls.md`
- Release/rollback: `docs/release_and_rollback.md`
- Gobernanza: `docs/data_governance.md`
- Runbooks: `docs/incident_runbooks.md`, `docs/operational_runbook.md`
- Promoción de ambientes: `docs/environment_promotion.md`

## Scaling readiness (fase 7 / prompt08)
- SLO/capacity: `docs/scaling/slo_and_capacity.md`
- Load testing: `docs/scaling/load_testing.md`, `loadtest/k6/query.js`
- Runbooks: `docs/operations/runbooks/high_latency.md`, `docs/operations/runbooks/bedrock_throttling.md`

## Security & audit readiness (fase 8 / prompt09)
- Audit pack: `docs/audit/audit_pack.md`, `docs/audit/evidence_checklist.md`
- IAM matrix: `docs/audit/iam_access_matrix.md`
- Security policy: `SECURITY.md`

## FinOps / cost controls (fase 9 / prompt10)
- Tagging standards: `docs/finops/tagging_standards.md`
- Cost investigation: `docs/finops/cost_investigation.md`
- FinOps pack: `docs/finops/finops_pack.md`

## Operational excellence (fase 10 / prompt11)
- Ops pack: `docs/operations/README.md`
- Ops validation: `scripts/ops/validate_ops_pack.py`

## Verification & handoff (fase 11 / prompt12)
- Acceptance matrix: `docs/acceptance/acceptance-criteria-matrix.md`
- Verification matrix: `docs/verification/verification-matrix.md`
- Release gates: `docs/release/release-gates-dev-staging-prod.md`
- Phase11 validation: `scripts/ops/validate_phase11_pack.py`

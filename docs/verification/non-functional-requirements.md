# Non-functional requirements (NFR) validation

Each NFR includes: target, how to measure, evidence, owner, risks.

## Latency
- Target: query p95 < 3s (starter)
- Measure: load test in staging; monitor total_ms
- Evidence: k6 results + dashboards
- Owner: Platform
- Risk: user trust, timeouts, higher cost

## Throughput
- Target: sustain 20 RPS for 15 minutes in staging with controlled 429 behavior
- Measure: k6 ramp scenarios + API throttling logs
- Evidence: load test report, API logs
- Owner: Platform
- Risk: dependency melt (Bedrock/OpenSearch)

## Error rate
- Target: 5xx < 0.5% rolling 5m
- Measure: CloudWatch metrics + logs
- Evidence: alarms and dashboards definitions
- Owner: Platform
- Risk: incident frequency increases

## Timeout/retry behavior
- Target: bounded retries only; no retry storms
- Measure: failure drills in staging
- Evidence: `docs/scaling/failure_testing.md`
- Owner: Platform
- Risk: cascading failures

## Observability coverage
- Target: request_id/correlation_id present in logs; key runbooks exist
- Measure: unit tests + ops validation
- Evidence: `tests/test_observability_unit.py`, `make ops-validate`
- Owner: Platform
- Risk: slow triage

## Cost boundaries
- Target: `MAX_TOP_K`, prompt bounds enforced; monitor usage proxies
- Measure: unit tests + runtime monitoring
- Evidence: `tests/test_guardrails_unit.py`, `docs/finops/*`
- Owner: Platform/FinOps
- Risk: runaway spend

## Security baseline
- Target: secrets not committed, state encrypted, TLS-only state access
- Measure: CI gitleaks + terraform validate/review
- Evidence: `.github/workflows/ci.yml`, `infra/terraform/bootstrap/main.tf`
- Owner: Security/Platform
- Risk: data exposure


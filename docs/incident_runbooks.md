# Incident runbooks (starter)

## SEV triage checklist
1. Confirm blast radius (dev/staging/prod).
2. Check API latency and 5xx.
3. Check Lambda errors and throttles.
4. Check Bedrock/OpenSearch health and quotas.
5. Apply mitigation: reduce throttling rate, reduce concurrency, disable risky changes.

## Common mitigations
- Reduce `MAX_TOP_K` and prompt limits to stabilize cost/latency.
- Temporarily increase reserved concurrency if safe.
- Roll back last deploy if error rate correlates with release.


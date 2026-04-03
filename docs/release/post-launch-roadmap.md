# Post-launch roadmap (30/60/90)

## 30 days (stabilize)
- Implement AWS Bedrock/OpenSearch clients with bounded retries/timeouts.
- Add auth (Cognito/JWT) and WAF posture for public exposure.
- Wire ingestion S3 event path in AWS.

## 60 days (scale and quality)
- Add golden question set automation for RAG quality.
- Add caching where safe (bounded TTL).
- Add async ingestion via SQS + DLQ if bursts occur.

## 90 days (maturity)
- Add canary releases with Lambda aliases.
- Expand governance (CloudTrail, access analyzer, budgets).
- Evaluate ECS/EKS for heavy workloads if needed.


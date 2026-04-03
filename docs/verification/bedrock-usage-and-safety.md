# Bedrock usage and safety verification

## Model configuration
- Model IDs are environment-driven (`BEDROCK_*_MODEL_ID`).
- Temperature/max tokens are environment-driven.

## Permissions
- IAM scoped to required model ARNs where possible.

## Throttling and retries
- In AWS: implement bounded retries with backoff+jitter for throttling.
- In local mode: ensure behavior is controlled and testable.

## Cost awareness
- Monitor usage proxies: prompt/context chars, sources_count.
- Tighten throttles and bounds on spikes.

## Safety/guardrails
- Input bounds: question/document char limits; top_k bound.
- Output: 500 errors do not leak internals.
- Future: Bedrock Guardrails integration.


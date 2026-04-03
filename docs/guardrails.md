# Guardrails strategy

## Goals
- Prevent oversized or abusive requests from causing cost spikes or latency collapse.
- Ensure answers are grounded in retrieved sources.
- Avoid leaking internal errors to callers.

## Implemented controls
- Input validation for required fields and types (handlers + request models).
- Size bounds:
  - `MAX_QUESTION_CHARS` (default 2000)
  - `MAX_DOC_CHARS` (default 200000)
  - `MAX_TOP_K` (default 10)
- Grounding behavior:
  - query responses include `sources` and timings
  - prompts instruct the model to cite `[SRC N]`
- Error handling:
  - 400 responses are controlled and specific
  - 500 responses return `internal error` without exception details

## Future hardening (AWS)
- Bedrock Guardrails integration for policy enforcement.
- Output moderation hooks for sensitive content classes.
- Tenant-based quotas and authn/authz (Cognito/JWT authorizer).


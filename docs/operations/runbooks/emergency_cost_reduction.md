# Runbook: emergency cost reduction

## Goal
Reduce spend quickly while keeping service minimally usable.

## Levers (order)
1. Reduce API rate limits.
2. Reduce `MAX_TOP_K`.
3. Reduce max prompt/document bounds.
4. Reduce Lambda reserved concurrency.
5. Disable non-essential ingestion workload temporarily.

## Post-action
- Record what was changed and why.
- Plan a safe revert after stabilization.


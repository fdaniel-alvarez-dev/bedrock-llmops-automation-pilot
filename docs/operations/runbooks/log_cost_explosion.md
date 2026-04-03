# Runbook: log cost explosion

## Symptoms
- CloudWatch Logs spend increases
- log volume spikes unexpectedly

## Actions
1. Verify log retention settings per environment.
2. Reduce log verbosity (`LOG_LEVEL`).
3. Ensure prompt bodies are not logged.
4. Consider sampling for noisy events.


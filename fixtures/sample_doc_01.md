# Runbook — Restart service X

To restart service X safely:

1. Confirm the deploy window is open.
2. Run the restart command on the primary instance.
3. Verify health checks and error rates.
4. If issues persist, rollback to the previous version.

Notes:
- Prefer restarting one node at a time.
- Capture incident timeline for postmortem.


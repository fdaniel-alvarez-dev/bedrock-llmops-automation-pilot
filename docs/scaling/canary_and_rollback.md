# Canary and rollback

## Options (Lambda/API Gateway)
- Lambda aliases with weighted routing (preferred for canary).
- Stage variables / separate stages per environment.

## Canary suggestion (starter)
- 5% traffic for 15 minutes
- 25% traffic for 30 minutes
- 100% if SLO signals are stable

## Metrics to watch
- 5xx rate
- p95 latency
- throttling (429)
- usage proxies (`prompt_chars`)

## Rollback triggers
- sustained 5xx > 1% over 5 minutes
- p95 latency doubles vs baseline
- Bedrock throttling sustained


# Runbook: ingestion backlog

## Symptoms
- documents not searchable after upload
- ingestion errors spike

## Actions
- If async queue exists, inspect backlog and DLQ
- Reduce ingestion concurrency
- Validate document sizes and types


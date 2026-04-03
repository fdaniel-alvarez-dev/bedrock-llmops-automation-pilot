# Data governance (initial)

## Data types
- Documents: runbooks, postmortems, operational procedures.
- Derived data: chunks, embeddings, vector index.

## Retention
- Configure CloudWatch log retention per environment.
- Define document retention per bucket policy (future: lifecycle rules).

## Auditability
- Enable CloudTrail in target AWS accounts (org-level recommended).
- Tag resources with `project`, `env`, `owner`.


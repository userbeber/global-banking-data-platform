# 09 — Revert, Rollback, and History Recovery

## Preferred recovery

- For a merged defective change, use a revert commit or GitHub's Revert action.
- For an unshared local feature branch, amend or reset only when needed and safe.
- Never force-push to `main` or rewrite public shared history to hide a mistake.
- Record the incident, impact, decision, and follow-up tests in the relevant issue / PR.

## Critical distinction

A Git revert changes source history. It does not reverse data already written to object storage, Kafka, or PostgreSQL. Data correction, compensation, replay, and recovery require pipeline-specific controls, idempotency, reconciliation, and audit evidence.

For the local project, preserve the existing `bank-postgres-data` volume. Do not run destructive `docker compose down -v`, `docker volume rm`, or database reset commands as a Git rollback procedure.

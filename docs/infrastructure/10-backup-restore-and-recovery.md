# 10 — Backup, Restore and Recovery

## Local learning environment

Named volumes preserve state across container stop/restart. This is persistence, not backup. For important synthetic test evidence, export a copy to a controlled local directory and verify it can be read.

## Production recovery design

Production must define RPO/RTO from Stage 7, cross-account backup, encryption, immutable retention where required, restore testing, catalog/metadata recovery, event replay, source re-extraction and reconciliation.

## Safe local operations

Use `docker compose stop` to stop services without removing volumes. Avoid `docker compose down -v`, `docker volume prune` and `docker system prune --volumes`. Never remove `bank-postgres-data`.

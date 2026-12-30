# 06 — Existing PostgreSQL Integration Boundary

## Existing state

The project already has a PostgreSQL 16 container named `bank-postgres`, database `banking_dev`, host port `5433`, named volume `bank-postgres-data`, 512 MiB memory and one CPU.

## Stage 15 decision

Do not place this database inside the new Compose file. Do not recreate, stop, rename, remove, or reinitialize it. Do not delete its named volume. This prevents accidental data loss and preserves validated Stage 10 schemas and fixtures.

## Connection contract

Host-run Python tools should use the existing host endpoint and the local credentials already held by the user. Never paste a password into terminal output, chat, Markdown or Git. Container-to-host access is a separate network design decision for Stage 16.

## Verification

Run `docker ps --filter name=bank-postgres` and verify the current port mapping. If its status differs from the established state, stop and investigate before changing it.

# 07 — Migration, rollback and data recovery

## Why software rollback is not data rollback

Re-deploying the previous application version may restore code behavior, but it does not automatically undo data already written, transformed, deleted, exported or published. Data-platform release planning must separate:

- application/code rollback;
- schema and contract compatibility;
- infrastructure recovery;
- data restoration or replay;
- checkpoint/watermark correction;
- consumer and dashboard consistency.

## Migration plan requirements

For each migration, record:

- migration identifier, owner and order;
- source/target schema and contract versions;
- additive, destructive or backfill classification;
- expected row/partition/volume impact and processing window;
- preconditions and backups/snapshots where appropriate;
- consumer compatibility and cutover strategy;
- execution idempotency and restart behavior;
- post-migration row counts, constraints, DQ rules and financial reconciliation;
- stop/abort conditions.

Prefer additive expand/contract migrations where appropriate: add new fields or structures, support old and new consumers during transition, migrate and verify, then retire old structures only after consumer signoff and retention requirements are met.

## Rollback/recovery plan requirements

Identify the last known-good release and its exact artifact digest. Describe how to restore application code, how to restore infrastructure safely, and separately how to restore/replay data. Include backup location/reference, recovery point objective, recovery time objective, owner, prerequisites and validation after recovery.

Do not assume Terraform can recreate deleted data or that a database restore is safe to run without coordination. Do not automatically reverse financial or ledger-like facts; use approved compensating/reconciliation processes. Preserve immutable Bronze/raw records where appropriate and replay through versioned logic under controlled reconciliation.

## Rollback decision

The incident/change authority decides whether to roll back, roll forward with a fix, pause consumers, or restore/replay data. Decision criteria include data integrity, consumer impact, security exposure, recovery time and risk of losing accepted transactions.

## Validation after recovery

Run smoke tests, schema/contract checks, record counts, completeness/uniqueness, freshness, reconciliation, lineage checks, downstream availability and business-owner acceptance before closing the recovery event.

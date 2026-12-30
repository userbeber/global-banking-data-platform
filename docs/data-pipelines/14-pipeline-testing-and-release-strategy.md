# 14 — Pipeline Testing and Release Strategy

## Test layers

1. **Contract tests:** validate producer payloads against Stage 12 schemas and compatibility policy.
2. **Unit tests:** transformation functions, key logic, currency rules, date/time normalization and error classification.
3. **Data quality tests:** uniqueness, non-null keys, accepted domains, referential integrity, ranges, freshness and volume drift.
4. **Integration tests:** source extraction -> Bronze -> Silver -> Gold with deterministic synthetic fixtures.
5. **Reconciliation tests:** event counts, amount totals, balanced journals and source-to-target controls.
6. **Replay/idempotency tests:** rerun identical input; verify no duplicate effects and deterministic output.
7. **Failure tests:** source unavailable, malformed event, schema version mismatch, late event, partial batch, worker restart and consumer outage.
8. **Performance/resilience tests:** representative load, peak burst, backfill and recovery; only in a suitably provisioned environment.
9. **Security tests:** role enforcement, row/column access, secret scanning, log redaction and audit evidence.

## Release gates

A release cannot proceed when critical contract tests, reconciliation controls, privacy/access tests or required regression tests fail. Record code version, schema version, test evidence, data snapshot and approver. Use backward-compatible migration or dual-read/dual-write only where it is explicitly designed and monitored.

## CI recommendation

Later CI workflows should run formatting/linting, Python unit tests, SQL/model tests, contract validation, synthetic end-to-end tests and secret scanning. CI must not require AWS credentials or create paid resources for ordinary pull requests. Infrastructure deployment pipelines require a separate protected approval path.

## Synthetic data rules

All checked-in fixtures must be synthetic and deterministic. Do not derive examples from customer records, live account numbers, real payment references or real investigation cases.

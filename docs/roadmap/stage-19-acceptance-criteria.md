# Stage 19 — Acceptance Criteria

## Mandatory

- [x] New synthetic golden records validate against the committed payment-event schema.
- [x] Gold output exactly matches per-currency expected counts and integer minor-unit totals.
- [x] Duplicate event IDs are rejected before Gold aggregation.
- [x] Negative and non-numeric amount values are rejected before Gold publication.
- [x] Settings representation does not expose object-store credentials.
- [ ] Populated `infra/local/.env` remains ignored and does not enter the package or Git diff.
- [x] Source-coordinate key stability is tested for repeated offsets and different offsets.
- [x] Focused Stage 19 suite passes.
- [x] Full `scripts/ci/run-local-checks.sh` passes.
- [ ] New tests are discovered in the existing `Python tests` required CI check.
- [ ] Staged diff contains no real data, credentials, generated Parquet, logs, local databases or Terraform state.
- [ ] PR review confirms the tests' scope and evidence limitations.

## Optional and reported separately

- [x] Local Redpanda/SeaweedFS integration demo passes using synthetic data.
- [x] Bounded DuckDB performance report is recorded with hardware/runtime context.
- [ ] Business owner completes and signs the UAT cases.

Optional boxes must remain unchecked unless actual evidence exists. No production-scale, AWS, regulatory or DR certification is implied.

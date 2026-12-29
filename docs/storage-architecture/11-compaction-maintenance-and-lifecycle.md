# 11 — Compaction, Maintenance and Storage Lifecycle

## Maintenance jobs

- Compact small files based on measured thresholds and write patterns.
- Rewrite manifests when metadata growth or planning latency warrants it.
- Expire snapshots only after retention and legal-hold checks.
- Remove orphan files only after a conservative age threshold and catalog/reference verification.
- Monitor metadata file growth and planning latency.
- Validate table reads and counts before/after maintenance.

## Lifecycle classes

| Data class | Candidate lifecycle | Mandatory guardrail |
|---|---|---|
| Raw payment evidence | Retention set by legal/records schedule | Legal hold, audit and deletion workflow |
| Curated current state | Retain while product active plus required history | Rebuild/recovery path |
| Financial close snapshots | Preserve approved close evidence per policy | Immutable approval and reproducibility |
| Temporary ML features | Shorter lifecycle where permitted | Model reproducibility and privacy review |
| Test fixtures | Keep synthetic only | Never contain real customer data |

Do not invent retention periods in this design. Actual values must be supplied by Legal, Compliance, Records Management and the relevant data owner for each jurisdiction and data class.

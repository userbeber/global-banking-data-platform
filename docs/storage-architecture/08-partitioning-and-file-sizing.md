# 08 — Partitioning and File Sizing Strategy

## Principles

1. Start from representative query predicates and data volume, not from a desire to partition every column.
2. Avoid high-cardinality partition columns such as customer ID.
3. Avoid excessively granular directories that create many tiny files.
4. Prefer Iceberg partition transforms (hidden partitioning) so queries use business columns rather than hard-coded physical directory paths.
5. Partitioning and sort/order strategy are table-specific and must be benchmarked.

## Initial hypotheses

| Table family | Candidate design | Reason / caveat |
|---|---|---|
| Payment events | `days(event_ts)` or month transform for low daily volume; evaluate day for very high volume | Time-bounded investigation and reporting; test skew and file counts |
| Ledger lines | `months(accounting_date)` with sort/order by legal entity, account, journal ID as appropriate | Period-close and account queries; keep legal entity as filter, not necessarily partition |
| Customer current state | Usually unpartitioned or coarse region/record status only if measured | Small/medium dimension; avoid high-cardinality fragmentation |
| Fraud alerts/cases | Date transform on created/event time; evaluate status/order clustering | Investigator time-window queries; avoid status-only partition skew |
| FX rates/reference | Usually small, compact tables | Avoid partition proliferation |

## File size

A planning target of roughly 256–512 MiB per data file can be used for large analytical workloads, but it is not a universal requirement. Choose file size, row groups and compression using measured scan patterns, write frequency and engine behavior. Small streaming micro-batches may require scheduled compaction.

## Required evidence

Benchmark representative filters, joins, partition pruning, bytes scanned, file count, median/p95 query latency, write amplification and compaction cost before finalizing each table's layout.

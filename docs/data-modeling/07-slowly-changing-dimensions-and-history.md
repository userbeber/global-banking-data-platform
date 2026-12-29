# 07 — Slowly Changing Dimensions and History

## Selection rules

| Type | Behavior | Appropriate example | Caution |
|---|---|---|---|
| SCD Type 0 | Retain original value | Immutable source-created timestamp | Only where immutability is required |
| SCD Type 1 | Overwrite corrected/current value | Correcting a non-historical spelling error under policy | Destroys prior value |
| SCD Type 2 | Insert a new version with effective dates and current flag | Customer segment or risk-tier history | Requires overlap/gap controls and surrogate keys |
| SCD Type 3 | Keep limited prior value in additional columns | A narrow before/after reporting need | Limited history; avoid as general audit history |

## SCD Type 2 requirements

- Define the business key and version surrogate key separately.
- Store `valid_from`, `valid_to` and `is_current`.
- Use a consistent half-open interval convention: `[valid_from, valid_to)`.
- Permit at most one current row per business key.
- Prevent overlapping effective intervals for a given business key.
- Define how late-arriving changes are backdated and how facts are restated or kept as originally reported.
- Record the source event, ingestion time and change reason for traceability.

## Local model

The customer and account dimensions in the local DDL illustrate Type 2 attributes. Partial unique indexes enforce one current row per canonical key. The DDL does not by itself prevent every possible interval overlap; the validation queries and production pipeline must check temporal overlaps.

## Temporal distinctions

Business-valid time answers when the fact was true in the business. System/recorded time answers when the platform knew it. For regulated or forensic use cases, consider bitemporal modeling where both timelines must be reconstructed.

# 06 — Silver Standardization and Quality

DuckDB reads newline-delimited JSON objects from the current processing batch. The Silver layer retains source fields and adds:
- `amount_minor_units_normalized` as an integer.
- `amount_major_units_derived` as a decimal display derivation.
- `pipeline_run_id`.
- `ingested_at_utc`.
- `source_topic`, `source_partition`, `source_offset` and payload fingerprint.

Quality gates require non-null event IDs, valid three-letter currency codes, integer minor units and unique event IDs within the curated batch. Identical duplicate payloads for the same event ID are deduplicated; conflicting payloads are quarantined. The original source payload remains in Bronze.

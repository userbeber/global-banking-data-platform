# 12 — Temporal Modeling and Event History

## Time fields

- `event_at`: time the source says the event occurred.
- `ingested_at`: time the platform received the record.
- `processed_at`: time a processing job handled the record.
- `valid_from` / `valid_to`: business-valid interval for a relationship or version.
- `accounting_date`: date assigned by accounting policy, not necessarily the event date.

## Late and out-of-order events

- Preserve original event identity and event time.
- Order only where the source contract provides a reliable sequence or ordering key.
- Define event-time watermarks and late-arrival correction windows.
- Make ingestion idempotent using source event identity and/or declared idempotency keys.
- Record corrections or reversals as explicit events; do not silently mutate event evidence.

## Financial and regulatory reconstruction

The model must support reconstruction of what the bank knew at a given system time and, where required, what was considered valid at a past business time. Bitemporal patterns may be required for high-risk reference data, customer status or regulatory restatement scenarios.

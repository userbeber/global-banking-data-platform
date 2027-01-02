# 07 — Quality, reconciliation and observability

Every planned and executed interval should produce evidence for:

- requested interval and policy version;
- source system, topic, partition set and offset ranges;
- source watermark and evaluation time;
- records observed, accepted, quarantined and deduplicated;
- JSON Schema version and quality-rule outcomes;
- counts and monetary totals by currency (never sum across currencies);
- Bronze/Silver/Gold object keys, row counts and checksums;
- committed offsets after successful publication;
- approval reference, Airflow DAG/run identifiers and final manifest state.

Alerts should distinguish no data expected, source late, partition missing, retention gap, stale source, schema failure, duplicate conflict, storage failure, reconciliation mismatch and authorization failure. Avoid placing event payloads, customer identifiers or credentials into logs.

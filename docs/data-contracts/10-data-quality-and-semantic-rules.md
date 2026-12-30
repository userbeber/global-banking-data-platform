# 10 — Data quality and semantic rules

JSON Schema validates structure. Additional semantic tests are required for banking meaning.

- Amount must be a non-negative integer in minor units.
- Currency must exist in governed currency reference data and its exponent must be applied correctly.
- Country must exist in the approved country reference data.
- `occurred_at` must be a valid timezone-aware timestamp; excessive future skew is quarantined or flagged.
- `event_id` uniqueness is enforced within the producer namespace through idempotent processing, not by JSON Schema alone.
- `payment_id` may appear in multiple lifecycle events; event count is not payment count.
- A terminal payment event must follow the domain's valid state-transition rules.
- Cross-currency debit/settlement comparisons require rate ID, rate timestamp, rate source and conversion direction.

Quality results must identify rule ID, contract version, producer, event ID, detection time and remediation outcome without leaking sensitive payload values into logs.

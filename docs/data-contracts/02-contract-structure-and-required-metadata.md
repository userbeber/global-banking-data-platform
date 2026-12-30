# 02 — Contract structure and required metadata

Every registered contract must include:

| Metadata | Requirement |
|---|---|
| Contract ID | Stable globally unique identifier |
| Name and domain | Business name and owning data domain |
| Version | Explicit major/minor or registry version |
| Producer | Registered system and accountable owner |
| Consumers | Named products, teams or registered subscriptions |
| Grain | Exactly what one record/event represents |
| Schema | Machine-readable schema and serialization format |
| Semantics | Definition, units, code sets and null meaning |
| Event time | Business occurrence time and timezone convention |
| Delivery | Batch/stream/API, cadence, ordering and replay policy |
| Quality | Validity, uniqueness, completeness and reconciliation rules |
| Security | Classification, masking, allowed purposes and residency |
| Lifecycle | Effective date, deprecation notice and end-of-life date |
| Support | Service tier, support contact and incident path |

## Payment event grain

One record represents one immutable payment lifecycle event emitted by a registered producer. A payment may have multiple events. Consumers must not assume one event per payment or treat event arrival order as business order. Use `event_id` for event identity and `occurred_at` for business event time; retain ingestion time separately in the platform envelope.

## Financial representation

`amount_minor_units` is an integer in the smallest currency unit (for example, 12550 means EUR 125.50). It must be interpreted with `currency_code`. Do not use binary floating-point for ledger arithmetic. Currency exponent rules must be sourced from governed reference data, not inferred from the number of decimal digits in a payload.

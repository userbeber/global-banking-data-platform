# 03 — Payment event contract v1

## Purpose

The contract represents a payment lifecycle event for ingestion into Payment Intelligence and downstream Fraud Detection, AML, Finance and Regulatory Reporting products.

## Required fields

- `event_id`: unique immutable event identifier.
- `event_type`: `PAYMENT_INITIATED`, `PAYMENT_SETTLED` or `PAYMENT_REJECTED`.
- `schema_version`: positive integer identifying the producer's schema version.
- `occurred_at`: RFC 3339 date-time for the business event.
- `payment_id`: stable payment business identifier.
- `customer_id`: pseudonymous customer key.
- `amount_minor_units`: non-negative integer in the currency's minor unit.
- `currency_code`: uppercase three-letter currency code.
- `country_code`: uppercase two-letter country code.
- `source_system`: registered producer identifier.

The machine-readable schema is `schemas/json/payment-event-v1.schema.json`.

## Semantic rules

- `event_id` must be unique within the producer's event namespace and stable across retries.
- A retry must reuse the same `event_id`; a corrected business event must use an explicitly governed correction/supersession pattern.
- `occurred_at` is not ingestion time. The platform adds `ingested_at` separately.
- Amounts are not comparable across currencies without an explicit FX conversion and rate provenance.
- Customer identifiers are pseudonymous references, not direct identity fields.
- Consumers deduplicate by producer plus `event_id`, not by payment ID.

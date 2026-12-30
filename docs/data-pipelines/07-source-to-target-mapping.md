# 07 — Source-to-Target Mapping Methodology

The canonical mapping register is `source-to-target-mapping.csv`. It is a logical design register, not a final physical column mapping. Confirm exact database columns against Stage 10 DDL and exact payment event attributes against Stage 12 JSON Schemas before implementation.

## Mapping dimensions

For each mapping record:

- source system/domain/entity and extraction method;
- source key, update sequence and event-time field;
- raw Bronze location and retention/classification;
- target Silver entity and conformance rule;
- target Gold product/dataset and grain;
- transformation rule and reference-data dependency;
- data-quality rule and reconciliation control;
- owner, consumer, freshness class and failure route.

## Mapping rules

1. Preserve source identifiers and provenance; create a separate enterprise key only under the approved identity-resolution design.
2. Keep effective time, event time, ingestion time and processing time distinct.
3. Normalize codes through governed reference datasets; preserve original source values for audit.
4. Use integer minor units or fixed precision for monetary fields. Keep currency code alongside every amount.
5. Store FX rate, rate type, source and effective timestamp used for any translation.
6. Treat delete/tombstone and reversal events as business-significant records with history.
7. Use explicit null semantics: unknown, not provided, not applicable and redacted are not interchangeable.
8. Record transformations and rule versions so that a product can be reproduced.

## Change control

A source schema change triggers impact analysis across contracts, Bronze parsing, Silver models, Gold products, tests and consumers. Breaking changes require a new compatible path or coordinated migration; never edit a published contract in place without review.

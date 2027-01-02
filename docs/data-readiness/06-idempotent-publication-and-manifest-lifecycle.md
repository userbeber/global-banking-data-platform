# 06 — Idempotent publication and manifest lifecycle

Stage 16 uses stable Bronze keys derived from Kafka topic/partition/offset, while Silver and Gold keys are run-scoped. That provides useful source-record identity but not deterministic replacement for a business-date partition.

Stage 23 must design the logical publication key from approved dimensions such as source system, data product, event-time interval, schema version and transformation version. Do not include a random run ID as the only identity for curated partition outputs.

Recommended manifest states:

1. `PLANNED` — interval, partition/offset plan and policy version recorded.
2. `AUTHORIZED` — named approval captured for the exact plan.
3. `RUNNING` — execution lock acquired; offsets and run identifier recorded.
4. `STAGED` — outputs written to an isolated staging prefix and validated.
5. `PUBLISHED` — deterministic publication pointer/commit manifest updated after validation.
6. `FAILED` or `ABORTED` — failure reason and safe recovery instruction recorded.

Do not claim atomicity between Kafka and S3. Use staged objects, a publication manifest/pointer, checksums and reconciled source coordinates. A retry must detect whether a partition was already published and either verify it or replace it according to an approved policy. Preserve previous published versions until the replacement is committed and verified.

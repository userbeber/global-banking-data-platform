# 09 — Resilience, Replay and Failure Testing

## Automated local controls

- Bronze and Quarantine object keys are deterministic for a given Kafka topic, partition and offset.
- Changing the offset changes the source-coordinate key.
- Event/customer identifiers are not embedded directly in those object keys.
- Invalid/duplicate records fail closed in the DuckDB transformation before Gold publication.

## Optional service-level exercises

The service integration wrapper can reveal broker, S3-compatible storage, consumer, transform and manifest failures under the existing Stage 16 implementation. Exercise only with synthetic data and disposable local resources.

## Out of scope

This package does not simulate deleting a Docker volume, destroying the PostgreSQL volume, multi-region failover, cloud credential expiry, or real disaster recovery. Destructive recovery tests require a separate isolated environment, verified backup and explicit recovery plan. Do not experiment against `bank-postgres-data`.

The existing pipeline is documented as at-least-once across Kafka and object storage; do not call it exactly-once. A stable source-coordinate object key helps make replay observable and reduces duplicate raw objects but is not a distributed transaction.

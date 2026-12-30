# ADR-0017: Payment Event Ingestion and Medallion Pipeline Implementation

- **Status:** Proposed for local implementation review
- **Date:** 2026-12-30
- **Decision owners:** Data Engineering and Platform Engineering
- **Related stages:** 10, 11, 12, 13, 14, 15 and 16

## Context

Stage 15 provides a local S3-compatible object store and a single Kafka-compatible broker. Stage 12 defines a versioned payment event contract. The project now needs a runnable path from event production through durable ingestion and analytical outputs.

## Decision

Implement a bounded Python pipeline using `confluent-kafka`, Boto3, DuckDB and the existing Stage 12 JSON Schema:
- Publish a synthetic contract-valid event to Redpanda.
- Consume with automatic offset commit disabled.
- Persist original bytes to an S3-compatible Bronze prefix.
- Validate, enrich and transform using DuckDB.
- Write Silver payment-event Parquet and a Gold currency-grain summary.
- Persist a run manifest and then commit source offsets.
- Quarantine invalid messages before acknowledging them.

## Reliability

The design provides at-least-once processing. Bronze keys are stable on topic, partition and offset. A crash after object writes but before offset commit can cause a redelivery. End-to-end exactly-once behavior is not claimed.

## Financial semantics

Amounts remain integer minor units as the source of truth. Gold aggregates group by currency. No cross-currency sum or FX conversion is performed. Currency-specific minor-unit exponents must come from approved reference data in a future production implementation.

## Scope boundaries

The pipeline uses synthetic fixtures, local SeaweedFS, Redpanda and DuckDB. It does not alter PostgreSQL. It does not register schemas in Redpanda Schema Registry; it validates against the versioned Stage 12 schema file. No paid AWS resources are created.

## Consequences

The project has an executable event-to-lakehouse path and run evidence. Operational scale, distributed orchestration, data catalog integration, enterprise IAM, production SLOs, multi-broker redundancy and disaster recovery remain open implementation work.

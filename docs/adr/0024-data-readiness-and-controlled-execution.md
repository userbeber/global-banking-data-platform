# ADR 0024 — Data Readiness and Controlled Pipeline Execution

- **Status:** Proposed; thresholds and business semantics require owner approval.
- **Date:** 2027-01-02
- **Decision scope:** Stage 23 foundation for the local synthetic Global Banking payment pipeline.

## Context

Stage 22 introduced Airflow orchestration and a Kafka backlog sensor. The sensor reports uncommitted offsets without consuming records. Kafka backlog alone does not prove that an event-time interval is complete, fresh, contract-valid, or safe to publish. Stage 16 consumes the next records for a bounded batch; it does not currently select a requested business-date interval or publish idempotent interval partitions.

## Decision

1. Define intervals as half-open UTC ranges `[start_utc, end_utc)` for the local technical proof of concept.
2. Treat `occurred_at` as event time. UTC event date is a technical development partition key only; it is not an approved banking business date.
3. Require an authoritative source event-time watermark to cover the requested interval plus an approved allowed-lateness threshold.
4. Require configured freshness thresholds and complete partition evidence from Kafka topic metadata.
5. Plan offsets with read-only Kafka metadata and timestamp lookup; do not consume records during readiness evaluation.
6. Require the consumer group's committed next offset to align with the planned interval start, unless an approved first-run policy establishes the effective start from the retention low watermark.
7. Return `READY_FOR_REVIEW` only when evidence passes and policy is approved. This decision is not an execution authorization.
8. Keep execution and publication disabled until interval-aware consumption, deterministic publication, duplicate handling, manifest state transitions, and human approval are implemented and tested.

## Consequences

- Missing watermarks, stale data, incomplete partition evidence, retention gaps, and offset mismatches fail closed.
- The initial evaluator is pure and offline. It does not connect to Kafka, alter offsets, access object storage, or trigger Airflow.
- Freshness, allowed lateness, empty-interval treatment, source owner, cutoff calendar, and banking business-date timezone remain explicit approval items.
- Local development uses synthetic payment events only. No AWS resources or PostgreSQL schema changes are part of this ADR.

## Alternatives considered

- **Use backlog count as readiness:** rejected because backlog is not a completeness or freshness guarantee.
- **Use Airflow schedule time as readiness:** rejected because a clock schedule does not prove source arrival.
- **Use current Kafka consumer offsets without interval selection:** rejected for historical/date-specific execution because Stage 16 consumes the next available records.
- **Enable execution immediately:** rejected until source interval selection and idempotent publication semantics are implemented.

# ADR 0020 — Layered Automated Testing and Financial Data Integrity

- **Status:** Proposed implementation for Stage 19; accepted after PR review.
- **Date:** 2026-12-31
- **Decision owners:** Platform engineering with data-product, security and business-owner review.

## Context

Stage 18 established repeatable CI checks, but a passing build or successful process does not establish the correctness of a banking result. The current local implementation contains a payment-event contract, a Kafka-to-object-store pipeline, DuckDB Silver/Gold transformations and synthetic payment fixtures. The current tests do not sufficiently challenge duplicate event IDs, negative normalized values, Gold reconciliation or credential-safe configuration representations.

## Decision

Use a layered `unittest` approach aligned with the repository's existing test framework. Extend the CI-discovered suite with deterministic golden-data, data-quality, security and replay-key tests. Reject negative normalized amounts and duplicate `event_id` groups before Gold aggregation. Exclude S3 credentials from `Settings` representations.

Keep service-backed Kafka/SeaweedFS tests opt-in behind an explicit environment confirmation. Keep performance testing as a bounded manual benchmark until representative workload definitions and approved SLOs exist. Provide UAT evidence templates without fabricating business approval.

## Consequences

- Existing Stage 18 status check names and workflow permissions remain unchanged.
- Invalid financial inputs and duplicate event IDs fail closed before Gold output is generated.
- Unit tests remain fast and independent of running Docker services.
- Optional integration tests write only synthetic events to disposable local development paths.
- Performance output is hardware-specific and cannot be generalized to production scale.

## Alternatives rejected

- Treating a successful pipeline exit code as proof of business correctness.
- Starting all Docker services for every unit test or pull request.
- Introducing pytest, Spark, Airflow, or AWS-dependent tests before these components are part of this repository's implementation dependencies.
- Using real banking data in test fixtures.

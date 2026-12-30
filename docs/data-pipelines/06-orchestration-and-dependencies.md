# 06 — Orchestration and Dependency Management

## 1. Separation of responsibilities

- **Orchestrator (Airflow reference):** schedules finite workflows, resolves dependencies, records task status, applies retry policies, initiates backfills and emits notifications.
- **Stream processor (Kafka + Spark Structured Streaming reference):** continuously consumes events, manages checkpoints and reports lag/throughput; it is not modelled as a single daily batch task.
- **Transformation framework (Spark/SQL/dbt-style):** owns deterministic transformation logic, tests and lineage metadata.
- **Data catalogue/metadata layer:** records dataset schema, owner, classification, lineage, freshness and certification state.

## 2. DAG design rules

Use small, reusable tasks with explicit inputs and outputs. A task should be safe to retry. Pass run IDs, business dates, source watermarks and dataset versions explicitly. Avoid hidden dependencies on a developer's local filesystem or current wall-clock time. Separate extraction, validation, transformation, reconciliation and publication so that failure location is visible.

## 3. Example daily customer snapshot dependencies

`source readiness -> extract customer/account changes -> Bronze validation -> Silver conformance -> referential checks -> Customer 360 Gold build -> freshness/quality gate -> publish -> consumer notification`.

## 4. Example payment analytics dependencies

The stream processor continuously captures events. A scheduled reconciliation workflow reads a bounded interval after source settlement/status feeds are available, compares counts and amounts, then publishes a certified reconciliation result. Fraud stream outputs may be near real time; reporting aggregates are refreshed according to their own freshness contract.

## 5. Retry policy

Retry transient infrastructure/network failures with bounded exponential backoff and jitter. Do not blindly retry deterministic data errors such as schema violations or invalid currency codes. Those records go to quarantine and create a data-quality incident. Set task-level timeouts, concurrency pools and max active runs based on source protection and workload capacity.

## 6. Dependency governance

Maintain a dataset-level dependency graph with upstream owner and expected availability. A missing non-critical enrichment source may allow a clearly labelled degraded product only if product owners approve that behaviour. A missing control-critical source must block certification/publication. Every exception must be observable and visible to consumers.

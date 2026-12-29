# 11 — Dependency and Resilience Engineering

## 1. Dependency map

For each data product, document dependencies on source systems, connectivity, identity and access, secrets/KMS, object storage, relational databases, Kafka, schema registry, compute, orchestration, metadata/catalog, query/serving and observability.

## 2. Dependency register fields

`dependency_id`, service owner, consumers, criticality, failure mode, timeout, retry policy, backoff/jitter, circuit-breaker behavior, idempotency key, queue/backlog limit, retention, fallback, recovery sequence, SLI contribution and runbook link.

## 3. Resilience patterns

- Timeouts: every network call has a bounded timeout.
- Retries: retry only transient failures; use exponential backoff and jitter.
- Idempotency: repeated delivery must not create duplicate business effects.
- Dead-letter handling: poison messages are quarantined with traceable reasons and controlled replay.
- Backpressure: protect downstream services from unbounded queues.
- Circuit breakers: stop repeated calls to unhealthy dependencies when appropriate.
- Bulkheads: isolate high-risk workloads so one failure does not exhaust all compute.
- Graceful degradation: expose stale/partial status rather than presenting stale data as fresh.

## 4. Source dependency policy

If a source system is unavailable, preserve already accepted data, expose source freshness and completeness, and follow the approved retry/replay policy. Never fabricate zero balances, empty transaction sets or “no alerts” to hide source unavailability.

## 5. Capacity and recovery

Track storage growth, Kafka lag, consumer backlog, Spark queue time, Airflow duration, database connections, query concurrency and backup duration. Recovery capacity must include enough headroom to process normal traffic plus backlog replay within the approved recovery objective.

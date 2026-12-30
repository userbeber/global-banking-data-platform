# 15 — Observability and Operational Runbooks

## Required telemetry

| Signal | What it reveals | Example dimension |
|---|---|---|
| Freshness / data age | Whether consumers see data on time | Product, region, business date |
| Throughput / volume | Source or processing volume changes | Topic, source, partition, entity |
| Consumer lag / queue depth | Stream processor cannot keep up | Consumer group, topic, partition |
| Processing duration | Slow stage or skew | Pipeline, task, input size |
| Error and quarantine rate | Contract or data-quality degradation | Schema version, reason code, source |
| Duplicate/conflict rate | Producer or retry/idempotency issue | Event type, key, source |
| Reconciliation variance | Financial or completeness issue | Currency, entity, period, lifecycle state |
| Resource/cost | Capacity and FinOps risk | Product, environment, job |
| Access/audit events | Unauthorized or unexpected data access | Principal, dataset, action |

## Alert design

Alert on actionable conditions tied to owner and runbook. Use warning/critical severity, deduplicate alerts, suppress known maintenance noise, and include run ID, product, affected window, safe diagnostic links and next action. Never include PII, payment payloads, secrets or full account identifiers in notifications.

## Initial runbook index

- **Producer unavailable:** verify approved source status, backlog/retention headroom, owner notification and safe resume point.
- **Schema rejection spike:** stop promotion of invalid data, inspect schema/version and error counts, engage producer owner, preserve quarantine evidence, test corrected events, then controlled replay.
- **Stream lag breach:** identify hot partitions, throughput or enrichment bottleneck, scale within limits, preserve offsets, confirm replay retention and validate recovery.
- **Batch failure:** identify failed task and deterministic/transient class; rerun only idempotent scope; verify watermark and output commit.
- **Reconciliation failure:** block certification, isolate affected source/time/currency, compare evidence and mappings, obtain finance/control owner decision before correction.
- **Privacy/security incident:** restrict access, preserve audit evidence, notify security/privacy owner and follow incident/legal response procedures.
- **Late regulatory input:** notify report owner, assess deadline and approved fallback, record deviation, do not fabricate or silently substitute values.

Each production runbook must add on-call ownership, contact route, severity, decision authority, exact dashboards/commands, rollback/replay steps and closure evidence. Those environment-specific details are intentionally not fabricated in this design package.

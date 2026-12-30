# 15 — FinOps, Cost Allocation and Unit Economics

## Objective

Make platform cost visible and actionable without compromising banking controls, availability or data integrity.

## Allocation dimensions

Attribute spend by environment, platform component, domain, data product, pipeline, workload owner and cost category. Shared costs require a documented allocation method (for example, measured consumption or an agreed proportional driver).

## Cost measures

Examples include cost per million processed events, cost per GB stored-month, cost per successful pipeline run, cost per published product refresh and compute cost per analytical query. Define numerator, denominator, time period and exclusions before comparing teams.

## Controls

- Budgets and forecast owners for each environment/product.
- Resource tags and mandatory owner/product identifiers.
- Alerts for spend anomalies and runaway workloads.
- Storage lifecycle and retention alignment.
- Partitioning, file sizing and compaction policies.
- Compute sizing, autoscaling limits and workload scheduling.
- Cost reviews for new pipelines and material architecture changes.

## Trade-offs

Optimize total cost of ownership, not isolated compute price. Include reliability, replay, egress, observability, security, licensing and support. Never reduce required retention, audit or security controls solely to save cost.

## Local lab

Use small synthetic datasets, bounded containers and DuckDB/Parquet. Record local resource usage as a learning observation, not an AWS cost benchmark.

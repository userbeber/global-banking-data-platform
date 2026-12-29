# 12 — Query and Serving Architecture

## Consumer patterns

- Analysts use Athena for ad hoc SQL over cataloged S3 tables.
- Curated BI workloads may use Athena or a semantic layer; use Redshift when measured concurrency, predictable latency, isolation or semantic-serving requirements justify it.
- ML workloads read point-in-time curated features from governed tables or a managed feature platform.
- APIs should serve operational needs from an application serving store/cache, not use S3 scans as a low-latency OLTP API.
- Regulatory extracts should be built from approved table snapshots and reconciled control totals.

## Workload isolation

Separate ingestion, transformation, interactive query, BI and ML compute where practical. Set concurrency/workgroup quotas, query timeouts, scan limits, cost alerts and priority classes. Do not let an analyst's exploratory scan starve an operationally important transformation.

## Serving contract

Every Gold product must document schema, grain, owner, allowed purpose, freshness, quality, correction policy, support route and consumer interface. Consumers must not infer semantics from filenames or directory names alone.

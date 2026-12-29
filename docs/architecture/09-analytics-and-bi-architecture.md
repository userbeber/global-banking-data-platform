# 09 — Analytics and BI Architecture

## 1. Consumer patterns

- Executive KPI dashboards: certified metrics with definitions, owner and refresh timestamp.
- Fraud and AML operations: operationally useful, access-controlled risk and case intelligence; not a replacement for approved case systems.
- Customer 360: governed profile, relationships, account context and freshness indicators.
- Credit risk analytics: point-in-time exposures, vintage, arrears and risk indicators.
- Finance: currency-aware reconciliation, close status and drill-through lineage.
- Regulatory reporting: controlled snapshots, reproducible transformations and approval evidence.

## 2. Serving layers

Gold lakehouse tables are the canonical analytical product interface. Athena is the AWS target for serverless SQL over governed data. Redshift is optional for workloads requiring predictable concurrency, workload management or warehouse-specific capabilities. A local PostgreSQL or DuckDB profile is only a demonstration substitute and is not a Redshift performance proxy.

## 3. Semantic and metric governance

Define metric names, formulas, grains, time windows, filters, units, currency treatment, late-arrival policy and owner in version control. Avoid duplicated KPI formulas across dashboards. Certified metrics should use governed semantic definitions or shared dbt models.

## 4. Access model

Use role- and purpose-based permissions, row-level filters for region/legal entity where needed, column masking for sensitive attributes and restricted workspaces for AML/PII. Dashboard access does not override underlying data policy.

## 5. Dashboard quality

Every dashboard shows data as-of time, refresh status, known limitations and metric definition link. Reconcile totals to authoritative ledger/control sources. Provide drill-through only when the user's access permits it.

## 6. Performance and cost

Set query concurrency, scan limits, workload priorities, cache/aggregate policy and data product SLA. Use partition pruning, columnar formats, compact files and materialized aggregates where measured. Monitor query latency, scan bytes, failed queries, concurrency and cost allocation.

## 7. Local demonstration

Use SQL queries over synthetic Parquet datasets through DuckDB or Trino, plus a lightweight BI front end if the workstation has sufficient capacity. Keep BI optional in the default Compose profile to protect the 7.8 GiB WSL memory budget observed during diagnostics.

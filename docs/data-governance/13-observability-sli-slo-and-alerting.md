# 13 — Data Observability, SLI, SLO and Alerting

## Four observability views

1. **Infrastructure:** CPU, memory, storage, network and service health.
2. **Pipeline:** run success, duration, lag, retries, checkpoints and throughput.
3. **Data:** freshness, volume, schema drift, quality, duplicates and reconciliation.
4. **Product:** consumer availability, freshness, completeness, latency and contract compliance.

## SLI/SLO distinction

An SLI is a measured indicator. An SLO is an approved target over a defined window. An SLA is an external or contractual commitment. Stage 7 remains authoritative for approved SLA/SLO/RTO/RPO values. This stage defines candidate indicators and ownership, not new numerical commitments.

## Alert design

Alerts need severity, detection query, affected product, owner/on-call route, runbook, user impact, deduplication and escalation. Page on actionable impact, not every transient retry. Use dashboards for trends and alerts for response-worthy conditions.

## Event-time and freshness

Measure source event time, ingestion time, processing completion time and product publication time separately. Define watermark/late-arrival behavior per pipeline. A technically successful job can still publish stale or incomplete data.

## Alert lifecycle

Detect → triage → declare incident → contain → recover/replay → validate reconciliation → communicate → post-incident review → improve control.

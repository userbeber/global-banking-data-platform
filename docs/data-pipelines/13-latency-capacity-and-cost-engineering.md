# 13 — Latency, Capacity and Cost Engineering

## Workload tiers

- **Event-critical:** payment events and fraud signals. Optimize end-to-end event age, consumer lag, enrichment latency and availability.
- **Operational near-real-time:** selected AML and payment operations feeds. Optimize bounded delay and completeness.
- **Scheduled analytical:** Customer 360, credit portfolio and routine finance datasets. Optimize completion before business deadlines.
- **Close/regulatory:** consolidation and reporting. Optimize determinism, controls, reproducibility and deadline adherence.

## Define latency correctly

Measure at least: source event time to platform landing; landing to Silver; Silver to product publication; and product publication to consumer availability. Report p50/p95/p99 where appropriate, not only averages. Distinguish processing lag from source publication delay.

## Capacity inputs

Estimate average and peak events/second, bytes/event, daily file volume, CDC change rate, retention, replay window, partition/key skew, enrichment fan-out, query concurrency, backfill size and regional replication. Include growth and peak-day assumptions. The enterprise scale figures in project documents are sizing assumptions, not local test evidence.

## Cost controls

- Use streaming only for latency-sensitive use cases.
- Compact small files and manage table snapshots/metadata according to the Iceberg operations plan.
- Set lifecycle/retention by data class and legal obligation.
- Push down filters and select only required columns.
- Bound backfill concurrency and use workload isolation.
- Track compute, storage, requests, data transfer and query scans by product/domain.
- Define owner and budget alert for each workload.

## Acceptance

Before production, load-test representative peak and replay conditions in an appropriately sized environment, prove the agreed Stage 7 SLOs, and record cost per product/run. Laptop test results must not be extrapolated to 100m transactions/day.

# 02 — Computer Resource Budget

## Known environment

Windows 11 Pro, AMD Ryzen 5 5600U, 15.3 GB physical RAM and Ubuntu WSL2 with approximately 7.8 GiB available. Docker Engine/Compose works. Existing PostgreSQL is limited to 512 MiB and one CPU.

## Stage 15 limits

| Component | Memory cap | CPU cap | Run pattern |
|---|---:|---:|---|
| Existing PostgreSQL | 512 MiB | 1 | Existing service; do not modify |
| SeaweedFS | 768 MiB | 0.75 | Start for storage exercises |
| Redpanda | 1.5 GiB | 1 | Start for streaming exercises |
| Python / DuckDB jobs | Small configurable inputs | Host dependent | Run after service checks |

These are Docker resource ceilings, not guaranteed actual consumption. Avoid running both new services, PostgreSQL, browser-heavy tools and large Python/Spark jobs simultaneously if memory pressure appears.

## Deferred components

Airflow, Spark standalone cluster, Kubernetes, multiple brokers and a full Prometheus/Grafana stack are deferred. Stage 16 should begin with lightweight host-run Python and DuckDB jobs; introduce heavier services only when a concrete need and resource budget are established.

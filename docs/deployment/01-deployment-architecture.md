# 01 — Deployment Architecture

## Deployment model

Stage 21 deploys two infrastructure services with Docker Compose and executes the existing application pipeline using the WSL host's Python virtual environment.

```text
Ubuntu WSL2 host
  ├── .venv / Python application
  │     └── scripts/pipeline/run-stage16-demo.sh
  │            ├── Kafka API ───────► Redpanda container
  │            └── S3 API ──────────► SeaweedFS container
  └── Docker Compose project: global-banking-local-infrastructure
        ├── gbg-redpanda ────────── gbg-redpanda-data
        └── gbg-seaweedfs ──────── gbg-seaweedfs-data

Outside deployment boundary: bank-postgres + bank-postgres-data
```

## Why host-run Python

The Stage 16 pipeline already has a bounded entry point, pinned dependencies and automated tests. Running it in `.venv` avoids adding another application container, image registry or build pipeline on a 15.3 GB laptop.

## Service boundaries

| Component | Runtime | Published endpoint | Persistent store |
|---|---|---|---|
| Redpanda | Docker Compose | `localhost:19092` | `gbg-redpanda-data` |
| SeaweedFS | Docker Compose | `127.0.0.1:8333` | `gbg-seaweedfs-data` |
| Payment pipeline | Python `.venv` on WSL | Connects to above | Local `artifacts/` + SeaweedFS |
| PostgreSQL | Existing independent container | Existing port `5433` | `bank-postgres-data`; outside Stage 21 |

The Stage 21 deployment scripts do not start, stop, recreate or migrate PostgreSQL.

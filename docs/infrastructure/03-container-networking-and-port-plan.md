# 03 — Container Networking and Port Plan

## Local endpoints

| Service | Host binding | Purpose |
|---|---|---|
| SeaweedFS S3 | `127.0.0.1:8333` | S3-compatible object API |
| Redpanda Kafka API | `127.0.0.1:19092` | Kafka-compatible producer/consumer endpoint |
| Redpanda Schema Registry | `127.0.0.1:18081` | Event schema API |
| Redpanda HTTP Proxy | `127.0.0.1:18082` | Optional HTTP streaming API |
| Existing PostgreSQL | Existing `127.0.0.1:5433` host mapping | Development relational database |

All new host ports bind to loopback. Do not change to `0.0.0.0` for convenience. The Compose network is isolated and project-specific.

## Container-to-container names

Compose clients use `seaweedfs:8333` and `redpanda:9092` from within the project network. Host-run clients use `127.0.0.1` ports.

## PostgreSQL boundary

The existing PostgreSQL container is not declared in this Compose file and is not attached automatically. WSL-host code should continue using the configured host connection on port 5433. A future containerized app can use an explicit host-gateway route after it is reviewed and tested; do not modify database networking blindly.

# 05 — Event Streaming Foundation

## Choice

Use a single Redpanda broker with Kafka API compatibility. The package pins the `v26.3.2` image from the current official single-broker Docker lab.

## Local endpoints

- Kafka API: `127.0.0.1:19092` from WSL host applications.
- Schema Registry: `http://127.0.0.1:18081`.
- HTTP Proxy: `http://127.0.0.1:18082` (optional).

Within the Compose network, use `redpanda:9092`.

## Development-only mode

The one-broker `dev-container` configuration and persistent volume are for local learning. It has no broker replication and cannot demonstrate production fault tolerance. Do not use it for live bank operations or real customer events.

## Future topic domains

Candidate Stage 16 topics include payment lifecycle events, customer change events, fraud signals and ledger posting events. Topic naming, retention, partitions, ACLs, schema compatibility and replay policy must be approved before implementation.

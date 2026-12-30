# ADR-0016: Local-First Infrastructure Foundation

- **Status:** Proposed / approved for local development exercise
- **Date:** 2026-12-30
- **Decision owners:** Platform Architecture and Data Engineering
- **Related stages:** 7, 9, 11, 12, 13, 14 and 15

## Context

The project needs executable infrastructure for later ingestion and transformation work, but the developer environment is a resource-limited Windows 11 / Ubuntu WSL2 laptop and the user has chosen not to incur AWS charges.

## Decision

Build a small local foundation with Docker Compose profiles:
- SeaweedFS single-node object storage with an S3-compatible API.
- One Redpanda broker for Kafka-compatible event streaming and Schema Registry.
- Existing PostgreSQL remains a separately managed service on host port 5433.
- Local services publish only to loopback interfaces and persist to project-specific named volumes.
- Terraform provides an AWS S3 reference with resource creation disabled by default.

## Guardrails

1. Do not alter or recreate `bank-postgres` or `bank-postgres-data`.
2. Keep services optional through Compose profiles.
3. Cap resource use and run services independently when laptop memory is constrained.
4. Do not publish service endpoints on all host interfaces.
5. Keep local credentials in an ignored `.env` file.
6. Do not execute Terraform apply or create AWS resources as part of this stage.
7. Distinguish single-node development behavior from production high availability.

## Alternatives

- Full Airflow + Spark + Kafka + catalog + observability stack: deferred because of laptop resource pressure and Stage 16 sequencing.
- MinIO community image: not selected because the upstream community repository was archived and its project distribution changed; SeaweedFS is used for the local S3-compatible exercise.
- AWS deployment now: deferred because the project is explicitly local-first and no paid resources are authorized.
- Reusing the existing PostgreSQL container inside this Compose stack: rejected to avoid ownership and volume changes.

## Consequences

The local platform can support synthetic object-store and event-stream exercises with a low operational footprint. It does not provide multi-node resilience, production IAM, cloud KMS, enterprise monitoring or production disaster recovery. Those gaps remain explicit design and implementation work.

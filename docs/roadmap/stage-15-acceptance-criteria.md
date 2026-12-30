# Stage 15 — Acceptance Criteria

## Required outcomes

- [ ] Local Compose configuration validates for storage and streaming profiles.
- [ ] SeaweedFS starts independently and exposes S3 only on loopback.
- [ ] Redpanda starts independently and exposes Kafka, Schema Registry and HTTP Proxy only on loopback.
- [ ] Local credentials are held in ignored `infra/local/.env` and are not staged.
- [ ] Both services have explicit resource limits and project-specific persistent volumes.
- [ ] Existing `bank-postgres` and `bank-postgres-data` are not changed, recreated, stopped or deleted.
- [ ] Stop scripts preserve all named volumes.
- [ ] Service catalog and port plan match Compose configuration.
- [ ] Terraform AWS resources are disabled by default and default plan is zero-resource.
- [ ] Terraform configuration is formatted and validates.
- [ ] No AWS apply, paid resource provisioning or credentials are required for Stage 15.
- [ ] Local single-node limitations and production-readiness gaps are explicitly documented.
- [ ] All services and diagrams agree with the documentation.

## Evidence

Capture Compose profile configuration checks, container status, S3 TCP endpoint check, Redpanda `rpk cluster info`, PostgreSQL status, Terraform formatting/validation/default plan and repository status.

## Exit decision

Stage 15 is complete when the local infrastructure is reproducible, service endpoints are verified, credentials and volumes are protected, existing PostgreSQL remains intact, Terraform remains disabled by default, and the platform owner approves the Stage 16 handoff.

A successful local deployment is not evidence of production availability, security certification or disaster recovery capability.

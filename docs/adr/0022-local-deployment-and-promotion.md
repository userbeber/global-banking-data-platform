# ADR-0022 — Local Deployment and Environment Promotion

- **Status:** Accepted for the local learning environment
- **Decision date:** 2026-12-31
- **Scope:** Stage 21 deployment controls

## Context

The platform has a local Docker Compose foundation (SeaweedFS and Redpanda), a host-run Python payment pipeline, Stage 18 CI/CD checks, Stage 19 automated tests, and Stage 20 release controls. The laptop/WSL2 environment is resource-constrained and must preserve existing PostgreSQL and local persistent data.

## Decision

1. Implement only a local deployment target in Stage 21.
2. Start only the existing `seaweedfs` and `redpanda` Compose services.
3. Use `docker compose up -d --no-recreate` and require the Stage 15 named volumes to exist.
4. Abort if an existing named container is not owned by the expected Compose project or mounts an unexpected volume.
5. Run the Python pipeline on the WSL host in the existing `.venv`; do not introduce Kubernetes or a second database.
6. Make the synthetic end-to-end smoke test a separate explicit operator command.
7. Preserve all persistent data. Rollback for this local stage means stopping the two services, not deleting their data.
8. Keep AWS deployment disabled and document the gates required for future development, staging and production targets.
9. Record deployment provenance and verification through a deployment manifest.

## Consequences

- Local deployment is repeatable and can be verified without paid cloud resources.
- Existing PostgreSQL remains outside the Stage 21 deployment boundary.
- Service upgrades that require container recreation are not automated by this package; they need a separate reviewed change.
- This single-node environment does not establish high availability, production security, disaster recovery or regulatory compliance.
- Cloud promotion requires an immutable Stage 20 release artifact, approved environment configuration, identity/network/security review, budget, monitoring and independent approvals.

## Rejected alternatives

- **Compose `down -v`:** rejected because it can delete persistent volumes.
- **Automatic service recreation:** rejected because the current stage must preserve existing local container state.
- **Kubernetes on the laptop:** rejected as unnecessary resource overhead for the current proof of concept.
- **Terraform apply to AWS:** rejected because no cloud account/budget/deployment authorization has been established for this educational deployment.

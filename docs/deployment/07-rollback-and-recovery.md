# 07 — Rollback and Recovery

## Local rollback semantics

For this local stage, rollback means stopping the two deployed infrastructure services while preserving the containers and persistent data. It does not mean deleting pipeline outputs, replaying Kafka data, restoring backups or reverting application commits.

```bash
# Stop only the named Stage 15 services after explicit confirmation.
bash scripts/deployment/rollback-local.sh --confirm-stop-local-services
```

The command uses Compose `stop` for `seaweedfs` and `redpanda`. It does not remove containers, networks, topics, object-store data or named volumes. PostgreSQL is not targeted.

## Resume

```bash
# Start/verify the existing services without automatic container recreation.
bash scripts/deployment/deploy-local.sh

# Verify health and expected persistent mounts.
bash scripts/deployment/verify-local.sh
```

## Production rollback requirements (future)

A production runbook must identify a previous immutable artifact, database/schema compatibility, data migration reversibility, feature-flag strategy, traffic rollback, backup/restore points, recovery objectives, approvers and objective abort thresholds. Do not assume a container rollback reverses data mutations.

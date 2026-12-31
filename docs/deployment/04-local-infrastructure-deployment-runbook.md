# 04 — Local Infrastructure Deployment Runbook

## Preconditions

- Ubuntu WSL2 and Docker Engine are available.
- Repository is at `~/projects/global-banking-data-platform`.
- `infra/local/.env` already exists, is private and Git-ignored.
- Stage 15 named volumes already exist.
- Existing database and volumes are preserved.

## Deploy

```bash
# Navigate to the repository root.
cd ~/projects/global-banking-data-platform

# Execute the guarded local infrastructure deployment.
bash scripts/deployment/deploy-local.sh

# Verify service health and persistent mounts.
bash scripts/deployment/verify-local.sh
```

## Expected service state

- `gbg-seaweedfs` is running and accepts a local TCP connection on `127.0.0.1:8333`.
- `gbg-redpanda` is running and responds to `rpk cluster info`.
- SeaweedFS remains mounted on `gbg-seaweedfs-data`.
- Redpanda remains mounted on `gbg-redpanda-data`.
- `bank-postgres` and `bank-postgres-data` remain outside the operation.

## Repeatability

The deployment uses `--no-recreate`. Re-running it starts stopped managed services or confirms they are available, without automatically recreating existing containers. Image/config upgrades are intentionally not performed by this runbook.

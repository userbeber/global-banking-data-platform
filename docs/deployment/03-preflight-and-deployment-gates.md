# 03 — Preflight and Deployment Gates

## Local preflight

Before deployment, an operator verifies:
1. The Stage 21 feature branch is the intended working branch and package contents have been reviewed.
2. Project tests and the complete local CI script pass.
3. `infra/local/.env` exists and remains ignored/private. Its values are never printed.
4. Docker Engine is reachable.
5. Both Stage 15 Compose profiles render successfully.
6. `gbg-seaweedfs-data` and `gbg-redpanda-data` already exist.
7. Existing named containers, when present, belong to the expected Compose project and use the expected volume mounts.
8. The service deployment command targets only SeaweedFS and Redpanda.

## Automated command

`bash scripts/deployment/deploy-local.sh` enforces the runtime-specific checks. It does not replace code review, test results or operator accountability.

## Fail-closed conditions

The deployment stops when `.env` is missing or exposed to group/other users, Docker is unavailable, Compose configuration is invalid, a required named volume is missing, or an existing container has unexpected ownership or mounts. Do not work around a failure by deleting containers or volumes. Investigate and reconcile the existing environment first.

# 13 — Build Runbook and Order of Operations

1. Confirm branch is clean and synchronized.
2. Confirm Docker is healthy.
3. Review existing running containers and volumes.
4. Extract the Stage 15 package and review its Compose YAML.
5. Create `infra/local/.env` and verify it is Git-ignored.
6. Run `docker compose --profile storage config --quiet`.
7. Start SeaweedFS; verify port 8333; stop it if not needed.
8. Start Redpanda separately; verify `rpk cluster info`; stop it if not needed.
9. Verify existing PostgreSQL is still running on port 5433.
10. Run the Terraform fmt/init/validate/default plan checks only.
11. Record evidence and review the Stage 15 acceptance criteria.
12. Stage, audit, commit and push only after all checks pass.

Never use destructive volume commands during this stage.

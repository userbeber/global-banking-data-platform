# Stage 21 Acceptance Criteria

- [ ] Stage 21 changes are applied on `feat/stage-21-deployment`, never directly to `main`.
- [ ] Package index has an idempotent Stage 21 entry.
- [ ] Stage 21 manifest policy tests pass.
- [ ] Full Python test suite and full local CI pass.
- [ ] Bash scripts pass syntax checks.
- [ ] Deployment preflight validates `.env` presence/private mode without printing values.
- [ ] Deployment uses only named services `seaweedfs` and `redpanda`.
- [ ] Deployment requires existing named data volumes and checks existing container ownership/mounts.
- [ ] Existing containers are not recreated automatically.
- [ ] PostgreSQL container and volume are not targeted.
- [ ] Infrastructure health checks pass.
- [ ] Synthetic Stage 16 end-to-end smoke test passes.
- [ ] Deployment manifest is completed and passes validation.
- [ ] No `.env`, generated artifacts, local data, Terraform state or secrets are staged.
- [ ] Pull request is reviewed and merged under existing branch protections.
- [ ] Local `main` is synchronized and validations are repeated after merge.

Passing these criteria validates the local proof of concept only, not production readiness.

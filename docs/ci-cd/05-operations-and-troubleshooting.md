# CI/CD Operations and Troubleshooting

## Local equivalent

```bash
# Execute Stage 18 local checks from the repository root.
bash scripts/ci/run-local-checks.sh
```

## Common failures

| Symptom | Likely cause | Response |
|---|---|---|
| Python tests fail | Regression or dependency incompatibility | Reproduce in `.venv`, inspect traceback, add a regression test and fix on a feature branch |
| Governance audit fails | Branch name is not allowed or governance files are missing | Use an approved prefix and lowercase hyphenated slug; do not bypass the audit |
| Compose config fails | YAML, interpolation or Compose schema error | Run `docker compose -f infra/local/compose.yaml config` locally and correct the file |
| Terraform init fails | Provider registry network or lock-file/platform issue | Check connectivity and lock file; never disable TLS verification or edit the lock file blindly |
| Terraform fmt fails | HCL formatting drift | Run `terraform -chdir=infra/terraform/aws-reference fmt -recursive`, review and commit the diff |
| Dependency audit reports vulnerability | Pinned direct/transitive package has an advisory | Read the advisory, identify a compatible patched version, test and update through a PR; do not auto-ignore it |
| Artifact safety fails | A protected path has been tracked | Remove the file from Git safely, rotate exposed credentials when applicable, and verify ignore rules |
| Delivery artifact skipped | PR/schedule event, failed gate or non-main push | Expected for PRs/schedules; inspect upstream gates for main pushes |
| Artifact upload fails | Artifact path missing or upload service unavailable | Inspect build step; `if-no-files-found: error` prevents silent empty delivery |

## Logs and privacy

Workflow logs are shared repository records. Do not print environment variables, tokens, credentials, customer payloads or `.env` contents. Use synthetic fixtures only. Redact sensitive data before posting logs in issues or pull requests.

## Ownership

The repository maintainer reviews failed checks, Dependabot proposals, action pins and dependency advisories. CI failures must be fixed or explicitly documented before a PR is merged.

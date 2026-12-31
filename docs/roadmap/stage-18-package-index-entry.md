## Stage 18 — CI/CD

- **Status:** Implementation package prepared; operational acceptance requires workflow installation, successful GitHub Actions runs and required-check configuration.
- **Scope:** Pull-request and main-branch CI, Python tests, governance audit, Compose/Terraform validation, dependency vulnerability audit, weekly Dependabot updates and source artifact delivery.
- **Key implementation:** `.github/workflows/ci.yml`, `.github/dependabot.yml`, `scripts/ci/`, `src/global_banking_ci/`, `tests/test_stage18_ci_cd.py`.
- **Decision record:** `docs/adr/0019-ci-cd-github-actions-and-artifact-delivery.md`.
- **Scope boundary:** Formal releases remain Stage 20; deployment remains Stage 21. No AWS resource creation is performed.

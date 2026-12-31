# Stage 17 Governance Scripts

Run scripts from the repository root with the project virtual environment active where Python is used.

- `audit-version-control.sh`: checks required governance files, current branch naming, whitespace, local secret ignore/tracking status, and hook executability.
- `install-git-hooks.sh`: configures this repository's `.githooks` path, commit template, and direct-main-push block.
- `uninstall-git-hooks.sh`: removes the local configuration installed by the installer.
- `new-work-branch.sh <prefix>/<slug>`: fetches and fast-forward synchronizes `main`, then creates a named work branch; requires a clean working tree.
- `test-local-hooks.sh`: safely tests rejection of a dummy protected filename and invalid commit subject; removes the staged test file and temporary message.
- `release-tag.sh vX.Y.Z`: creates an annotated local tag from a clean `main`; never pushes automatically.
- `update-package-index.sh`: appends the Stage 17 entry idempotently to `PACKAGE_INDEX.md`.
- `check_git_policy.py`: validates branch names, commit subjects, and version tags.

These tools do not run migrations, start containers, access AWS, alter PostgreSQL, or publish releases.

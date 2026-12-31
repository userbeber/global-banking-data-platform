#!/usr/bin/env bash
set -euo pipefail

# Append the Stage 20 package entry without replacing or reformatting the index.
python3 - <<'PY'
from pathlib import Path

path = Path("PACKAGE_INDEX.md")
if not path.is_file():
    raise SystemExit("PACKAGE_INDEX.md was not found; run this script from the repository root.")
content = path.read_text(encoding="utf-8")
marker = "<!-- STAGE_20_RELEASE_MANAGEMENT -->"
if marker in content:
    print("Stage 20 package-index entry already exists; no change made.")
else:
    entry = """\n\n<!-- STAGE_20_RELEASE_MANAGEMENT -->
## Stage 20 — Release Management

- `README_STAGE_20.md` — Stage 20 scope, implementation and safety instructions.
- `docs/release-management/` — release policy, SemVer, lifecycle, manifest, approvals, GitHub Releases, migration/recovery, hotfix, runbooks and audit model.
- `config/release/` — release policy and manifest template.
- `src/global_banking_release/` — SemVer, manifest readiness and read-only release planning controls.
- `scripts/release/manage-release.py` — release-management CLI; does not create tags, publish releases or deploy.
- `tests/test_stage20_release_management.py` — automated release-control tests.

Stage 20 separates release approval/publication from Stage 21 deployment. No production release is created by installing this package.
"""
    path.write_text(content.rstrip() + entry, encoding="utf-8")
    print("Stage 20 package-index entry appended.")
PY

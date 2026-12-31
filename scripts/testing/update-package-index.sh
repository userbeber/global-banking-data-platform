#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root and index file.
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo 'ERROR: run this script inside the Git repository.' >&2
    exit 1
}
cd "$REPO_ROOT"
INDEX='PACKAGE_INDEX.md'
MARKER='## Stage 19 — Automated Testing'

# Fail rather than append a duplicate Stage 19 section.
if grep -Fq "$MARKER" "$INDEX"; then
    echo 'PASS: Stage 19 package index entry already exists; no changes made.'
    exit 0
fi

cat >> "$INDEX" <<'STAGE19_PACKAGE_INDEX_END'

## Stage 19 — Automated Testing

- **Status:** Implementation package prepared; acceptance requires focused and full test suites, review, and PR checks.
- **Scope:** Layered automated tests, synthetic golden payment data, data-quality and financial reconciliation checks, security regression, replay-key tests, optional local service integration and bounded performance evidence.
- **Key implementation:** `tests/test_stage19_*.py`, `data/testing/golden/`, `scripts/testing/`, `docs/testing/`.
- **Decision record:** `docs/adr/0020-automated-testing-strategy.md`.
- **Scope boundary:** Formal release management remains Stage 20; deployment remains Stage 21. Production-scale performance, cloud/DR certification and business UAT approval are not inferred from local tests.
STAGE19_PACKAGE_INDEX_END

echo 'PASS: Stage 19 package index entry added.'

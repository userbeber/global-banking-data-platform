#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root and move to it.
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

# Confirm the integrity and secret-redaction code changes are present.
grep -Fq 'OR amount_minor_units_normalized < 0' src/global_banking_pipeline/transform.py
grep -Fq 'duplicate event_id group(s)' src/global_banking_pipeline/transform.py
grep -Fq 's3_access_key: str = field(repr=False)' src/global_banking_pipeline/settings.py
grep -Fq 's3_secret_key: str = field(repr=False)' src/global_banking_pipeline/settings.py

echo 'PASS: Stage 19 integrity and secret-redaction controls are present.'

# Run only the focused Stage 19 automated tests; this does not start Docker services.
python -m unittest discover -s tests -p 'test_stage19_*.py' -v

# Compile project source, scripts and tests.
python -m compileall -q src scripts tests

# Check whitespace in tracked and staged differences.
git diff --check
git diff --cached --check

echo 'STAGE 19 AUTOMATED TESTING: PASS'

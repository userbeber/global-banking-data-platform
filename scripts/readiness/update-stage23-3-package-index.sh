#!/usr/bin/env bash
# Append the Stage 23.3 implementation to PACKAGE_INDEX.md.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
INDEX_FILE="${REPO_ROOT}/PACKAGE_INDEX.md"

if [[ ! -f "${INDEX_FILE}" ]]; then
    echo "ERROR: PACKAGE_INDEX.md not found." >&2
    exit 1
fi

HEADING="### Stage 23.3 — UTC event-date partition selection"

if grep -Fq "${HEADING}" "${INDEX_FILE}"; then
    echo "PASS: Stage 23.3 is already present in PACKAGE_INDEX.md"
    exit 0
fi

cat >> "${INDEX_FILE}" <<'ENTRY'

### Stage 23.3 — UTC event-date partition selection
- Scope: pure UTC event-time interval splitting, deterministic `event_date=YYYY-MM-DD` technical partition selection, a JSON Schema, offline CLI, tests, and design documentation.
- Boundary: planning only. Execution and publication remain disabled; UTC event dates are not approved banking business dates.
ENTRY

echo "PASS: Added Stage 23.3 to PACKAGE_INDEX.md"

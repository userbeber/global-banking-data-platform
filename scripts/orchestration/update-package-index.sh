#!/usr/bin/env bash
# Append Stage 22 to the existing package index without replacing prior entries.
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
INDEX_FILE="${REPO_ROOT}/PACKAGE_INDEX.md"
if [[ ! -f "${INDEX_FILE}" ]]; then
    echo "ERROR: PACKAGE_INDEX.md not found." >&2
    exit 1
fi
python3 - "${INDEX_FILE}" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
content = path.read_text(encoding="utf-8")
heading = "## Stage 22 — Implement Workflow Orchestration"
if heading in content:
    print("PASS: Stage 22 is already present in PACKAGE_INDEX.md")
    raise SystemExit(0)
entry = (
    "\n\n" + heading + "\n"
    "- Package: `GLOBAL_BANKING_STAGE_22_ORCHESTRATION.zip`\n"
    "- Scope: Apache Airflow 3.4.1 local orchestration, TaskFlow DAGs, data-readiness sensor, "
    "bounded retries/parameters, deployment scripts and backfill planning boundary.\n"
    "- Uses a separate ignored Airflow venv and local SQLite metadata; AWS remains disabled.\n"
)
path.write_text(content.rstrip() + entry, encoding="utf-8")
print("PASS: Added Stage 22 to PACKAGE_INDEX.md")
PY

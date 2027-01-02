#!/usr/bin/env bash
# Append Stage 23 to PACKAGE_INDEX.md without replacing earlier stages.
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
heading = "## Stage 23 — Data Readiness and Controlled Pipeline Execution"
if heading in content:
    print("PASS: Stage 23 is already present in PACKAGE_INDEX.md")
    raise SystemExit(0)
entry = (
    "\n\n" + heading + "\n"
    "- Package: `GLOBAL_BANKING_STAGE_23_DATA_READINESS.zip`\n"
    "- Scope: readiness evidence contract, UTC interval validation, source-watermark completeness, "
    "Kafka partition/offset evidence validation, policy-driven freshness gates and offline evaluation.\n"
    "- Execution and publication remain disabled until thresholds, business-date semantics, "
    "partition-aware consumption and idempotent publication are approved and tested.\n"
)
path.write_text(content.rstrip() + entry, encoding="utf-8")
print("PASS: Added Stage 23 to PACKAGE_INDEX.md")
PY

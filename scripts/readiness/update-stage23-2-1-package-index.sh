#!/usr/bin/env bash
# Append Stage 23.2.1 to the package index idempotently.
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
heading = "### Stage 23.2.1 — Kafka event-time and interval planning"
if heading in content:
    print("PASS: Stage 23.2.1 is already present in PACKAGE_INDEX.md")
    raise SystemExit(0)
entry = (
    "\n\n" + heading + "\n"
    "- Package: `GLOBAL_BANKING_STAGE_23_2_1_EVENT_TIME_KAFKA_PLANNER.zip`\n"
    "- Scope: explicit UTC `occurred_at` to Kafka CreateTime publishing, a synthetic-only Stage 23 topic, and read-only timestamp/offset candidate planning.\n"
    "- Candidate offsets are advisory only; event-time completeness, source watermark and execution authorization remain disabled.\n"
)
path.write_text(content.rstrip() + entry, encoding="utf-8")
print("PASS: Added Stage 23.2.1 to PACKAGE_INDEX.md")
PY

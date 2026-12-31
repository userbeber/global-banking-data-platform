#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
INDEX_FILE="${REPO_ROOT}/PACKAGE_INDEX.md"

# Require the existing package index so this script cannot silently create a replacement.
if [[ ! -f "${INDEX_FILE}" ]]; then
    echo "ERROR: PACKAGE_INDEX.md was not found." >&2
    exit 1
fi

# Append the Stage 21 entry once, preserving all existing index content.
python3 - "${INDEX_FILE}" <<'PY'
# Import standard-library path and command-line helpers.
from pathlib import Path
import sys

# Resolve the existing package index path.
index_path = Path(sys.argv[1])

# Read the package index exactly as UTF-8 text.
content = index_path.read_text(encoding="utf-8")

# Define the unique heading used to detect an existing Stage 21 entry.
heading = "## Stage 21 — Deploy the Data Platform"

# Exit successfully when this stage has already been indexed.
if heading in content:
    print("PASS: Stage 21 is already present in PACKAGE_INDEX.md")
    raise SystemExit(0)

# Define the additive index entry.
entry = (
    "\n\n"
    + heading
    + "\n"
    + "- Package: `GLOBAL_BANKING_STAGE_21_DEPLOYMENT.zip`\n"
    + "- Scope: guarded local deployment, service verification, synthetic pipeline smoke test, "
    + "deployment evidence and promotion controls.\n"
    + "- AWS resources remain disabled; PostgreSQL and existing persistent volumes are protected.\n"
)

# Preserve the original content and append the new stage entry.
index_path.write_text(content.rstrip() + entry, encoding="utf-8")
print("PASS: Added Stage 21 to PACKAGE_INDEX.md")
PY

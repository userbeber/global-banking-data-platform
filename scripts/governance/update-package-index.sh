#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

index="PACKAGE_INDEX.md"
entry="docs/roadmap/stage-17-package-index-entry.md"
marker="## Stage 17 — Version Control"

if [[ ! -f "$index" || ! -f "$entry" ]]; then
    echo "ERROR: expected PACKAGE_INDEX.md and $entry." >&2
    exit 1
fi
if grep -Fq "$marker" "$index"; then
    echo "PASS: Stage 17 is already present in PACKAGE_INDEX.md; no change made."
    exit 0
fi

printf '\n' >> "$index"
cat "$entry" >> "$index"
echo "PASS: appended the Stage 17 entry to PACKAGE_INDEX.md."

#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root and the Stage 18 package-index entry.
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

index="PACKAGE_INDEX.md"
entry="docs/roadmap/stage-18-package-index-entry.md"
marker="## Stage 18 — CI/CD"

# Do not modify the index if the Stage 18 entry is already present.
if grep -Fq "$marker" "$index"; then
    echo "PASS: Stage 18 is already present in PACKAGE_INDEX.md; no change made."
    exit 0
fi

# Fail safely if the package-index entry is missing.
if [[ ! -f "$entry" ]]; then
    echo "ERROR: Stage 18 package-index entry is missing: $entry" >&2
    exit 1
fi

# Append the reviewed Stage 18 entry exactly once.
printf '\n' >> "$index"
cat "$entry" >> "$index"
echo "PASS: Stage 18 entry appended to PACKAGE_INDEX.md."

#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

configured="$(git config --local --get core.hooksPath || true)"
if [[ "$configured" == ".githooks" ]]; then
    git config --local --unset core.hooksPath
fi

template="$(git config --local --get commit.template || true)"
if [[ "$template" == ".gitmessage" ]]; then
    git config --local --unset commit.template
fi

git config --local --unset gbg.blockDirectMainPush 2>/dev/null || true

echo "PASS: Stage 17 local hook settings removed."
echo "The committed .githooks files remain in the repository but are inactive."

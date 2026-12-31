#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

if [[ $# -ne 1 ]]; then
    echo "Usage: bash scripts/governance/new-work-branch.sh <prefix>/<slug>" >&2
    exit 2
fi

branch_name="$1"
python3 scripts/governance/check_git_policy.py branch "$branch_name"

if [[ -n "$(git status --porcelain)" ]]; then
    echo "ERROR: working tree is not clean. Commit or safely stash your work first." >&2
    exit 1
fi

current_branch="$(git branch --show-current)"
if [[ "$current_branch" != "main" ]]; then
    echo "ERROR: create new work branches from main (current branch: $current_branch)." >&2
    exit 1
fi

git fetch origin
git pull --ff-only origin main
git switch -c "$branch_name"

echo "PASS: created $branch_name from synchronized main."

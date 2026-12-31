#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

# ZIP extraction on a Windows-mounted filesystem may not preserve executable bits.
chmod +x .githooks/pre-commit .githooks/commit-msg .githooks/pre-push

if [[ ! -x .githooks/pre-commit || ! -x .githooks/commit-msg || ! -x .githooks/pre-push ]]; then
    echo "ERROR: expected executable hooks are missing. Re-extract the Stage 17 package." >&2
    exit 1
fi

existing_hooks_path="$(git config --local --get core.hooksPath || true)"
if [[ -n "$existing_hooks_path" && "$existing_hooks_path" != ".githooks" ]]; then
    echo "ERROR: another local hooks path is configured: $existing_hooks_path" >&2
    echo "Review it and resolve the conflict manually; no settings were changed." >&2
    exit 1
fi

git config --local core.hooksPath .githooks
git config --local commit.template .gitmessage
git config --local gbg.blockDirectMainPush true

echo "PASS: Stage 17 Git hooks installed for this repository only."
echo "Configured: core.hooksPath=.githooks"
echo "Configured: commit.template=.gitmessage"
echo "Configured: gbg.blockDirectMainPush=true"
echo "Direct pushes to main are now blocked locally; use a feature branch and PR."

#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

failures=0
check_file() {
    local path="$1"
    if [[ -f "$path" ]]; then
        echo "PASS: $path exists"
    else
        echo "FAIL: $path is missing"
        failures=$((failures + 1))
    fi
}

for path in \
    .gitattributes .gitmessage .github/PULL_REQUEST_TEMPLATE.md .github/CODEOWNERS \
    .githooks/pre-commit .githooks/commit-msg .githooks/pre-push \
    scripts/governance/install-git-hooks.sh scripts/governance/check_git_policy.py \
    scripts/governance/new-work-branch.sh scripts/governance/release-tag.sh \
    scripts/governance/test-local-hooks.sh \
    src/global_banking_governance/policy.py tests/test_stage17_version_control.py; do
    check_file "$path"
done

branch="$(git branch --show-current)"
if [[ -n "$branch" ]]; then
    if python3 scripts/governance/check_git_policy.py branch "$branch"; then
        :
    else
        failures=$((failures + 1))
    fi
else
    echo "FAIL: detached HEAD; switch to a named branch."
    failures=$((failures + 1))
fi

if git diff --check && git diff --cached --check; then
    echo "PASS: Git whitespace checks"
else
    failures=$((failures + 1))
fi

if git check-ignore -q infra/local/.env 2>/dev/null; then
    echo "PASS: infra/local/.env is ignored"
else
    echo "WARN: infra/local/.env is not currently present or is not ignored; inspect the repository-specific ignore rules."
fi

if git ls-files --error-unmatch infra/local/.env >/dev/null 2>&1; then
    echo "FAIL: infra/local/.env is tracked"
    failures=$((failures + 1))
else
    echo "PASS: infra/local/.env is not tracked"
fi

if [[ -f .githooks/pre-commit && -f .githooks/commit-msg && -f .githooks/pre-push ]]; then
    echo "PASS: all Git hook files exist (installer will set executable bits)"
else
    echo "FAIL: one or more Git hook files are missing"
    failures=$((failures + 1))
fi

if [[ "$failures" -eq 0 ]]; then
    echo "STAGE 17 VERSION-CONTROL AUDIT: PASS"
else
    echo "STAGE 17 VERSION-CONTROL AUDIT: FAIL ($failures issue(s))"
    exit 1
fi

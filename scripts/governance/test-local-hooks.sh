#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

if ! git diff --cached --quiet; then
    echo "ERROR: the index has staged changes. Run this hook test before staging project files." >&2
    exit 1
fi

chmod +x .githooks/pre-commit .githooks/commit-msg .githooks/pre-push

test_file=".stage17-hook-negative-test.pem"
message_file="$(mktemp)"
cleanup() {
    git rm --cached --ignore-unmatch -- "$test_file" >/dev/null 2>&1 || true
    rm -f -- "$test_file" "$message_file"
}
trap cleanup EXIT

# Stage a harmless dummy file with a protected extension; never commit it.
printf '%s\n' 'STAGE17_DUMMY_TEST_VALUE_NOT_A_REAL_SECRET' > "$test_file"
git add -f -- "$test_file"
if .githooks/pre-commit; then
    echo "FAIL: pre-commit did not reject the synthetic protected-file test." >&2
    exit 1
else
    echo "PASS: pre-commit rejected a synthetic protected-file path."
fi

git rm --cached --ignore-unmatch -- "$test_file"
rm -f -- "$test_file"

# Validate both negative and positive commit-message paths.
printf '%s\n' 'this is not a conventional commit' > "$message_file"
if .githooks/commit-msg "$message_file"; then
    echo "FAIL: commit-msg accepted an invalid subject." >&2
    exit 1
else
    echo "PASS: commit-msg rejected an invalid subject."
fi

printf '%s\n' 'feat(governance): validate local Git hooks' > "$message_file"
.githooks/commit-msg "$message_file"
echo "PASS: commit-msg accepted a valid Conventional Commit subject."
echo "STAGE 17 LOCAL HOOK TEST: PASS"

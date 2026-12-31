#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script from inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

if [[ $# -ne 1 ]]; then
    echo "Usage: bash scripts/governance/release-tag.sh vMAJOR.MINOR.PATCH" >&2
    exit 2
fi

tag_name="$1"
python3 scripts/governance/check_git_policy.py tag "$tag_name"

if [[ "$(git branch --show-current)" != "main" ]]; then
    echo "ERROR: release tags must be created from main." >&2
    exit 1
fi
if [[ -n "$(git status --porcelain)" ]]; then
    echo "ERROR: working tree must be clean before creating a release tag." >&2
    exit 1
fi
if git rev-parse -q --verify "refs/tags/$tag_name" >/dev/null; then
    echo "ERROR: tag already exists: $tag_name" >&2
    exit 1
fi

git tag -a "$tag_name" -m "Global Banking Group data platform $tag_name"
echo "PASS: created annotated local tag $tag_name."
echo "Review and push the tag explicitly when the release is approved: git push origin $tag_name"

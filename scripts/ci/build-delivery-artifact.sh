#!/usr/bin/env bash
set -euo pipefail

# Resolve the repository root so this script works from any current directory.
REPO_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "ERROR: run this script inside the Git repository." >&2
    exit 1
}
cd "$REPO_ROOT"

# Deliver only the protected integration branch.
branch="$(git branch --show-current)"
if [[ "$branch" != "main" ]]; then
    echo "ERROR: delivery artifacts may be built only from main (current branch: ${branch:-detached HEAD})." >&2
    exit 1
fi

# Require a clean checkout so the artifact is exactly reproducible from a Git commit.
if [[ -n "$(git status --porcelain)" ]]; then
    echo "ERROR: the working tree must be clean before building a delivery artifact." >&2
    exit 1
fi

# Reject tracked secrets, local state, databases and generated data before packaging.
git ls-files -z | PYTHONPATH="$REPO_ROOT/src" python3 -m global_banking_ci.artifacts --check-paths

# Capture the exact Git revision and commit timestamp used by the archive.
commit_sha="$(git rev-parse HEAD)"
short_sha="$(git rev-parse --short=12 HEAD)"
commit_timestamp="$(git show -s --format=%cI HEAD)"
repository="global-banking-data-platform"
ref="refs/heads/main"
archive_name="${repository}-main-${short_sha}.zip"
prefix="$repository"

# Keep generated outputs in the ignored artifacts directory.
output_dir="$REPO_ROOT/artifacts/delivery"
mkdir -p "$output_dir"
archive_path="$output_dir/$archive_name"
manifest_path="$output_dir/${archive_name%.zip}.manifest.txt"
checksum_path="$output_dir/$archive_name.sha256"

# Archive committed source only; untracked files and the .git directory are excluded.
git archive --format=zip --prefix="$prefix/" "$commit_sha" --output="$archive_path"

# Build the manifest from the immutable Git revision, not local environment data.
PYTHONPATH="$REPO_ROOT/src" python3 - "$repository" "$ref" "$commit_sha" "$commit_timestamp" "$archive_name" > "$manifest_path" <<'PY'
import sys
from global_banking_ci.artifacts import render_manifest

print(render_manifest(*sys.argv[1:]), end="")
PY

# Include the build manifest inside the ZIP for provenance after extraction.
python3 - "$archive_path" "$manifest_path" "$prefix" <<'PY'
import sys
import zipfile

archive_path, manifest_path, prefix = sys.argv[1:]
with zipfile.ZipFile(archive_path, mode="a", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
    bundle.write(manifest_path, arcname=f"{prefix}/BUILD-MANIFEST.txt")
PY

# Calculate a SHA-256 checksum after the embedded manifest has been added.
(cd "$output_dir" && sha256sum "$archive_name") > "$checksum_path"
printf 'sha256=%s\n' "$(cut -d ' ' -f1 "$checksum_path")" >> "$manifest_path"

echo "PASS: source delivery artifact created."
echo "Commit: $commit_sha"
echo "Archive: $archive_path"
echo "Manifest: $manifest_path"
echo "Checksum: $checksum_path"

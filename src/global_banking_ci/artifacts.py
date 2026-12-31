"""Safe tracked-path checks and build-manifest helpers for Stage 18 delivery."""

from __future__ import annotations

import re
import sys
from pathlib import PurePosixPath

_ALLOWED_ENV_EXAMPLES = {".env.example"}
_BLOCKED_SUFFIXES = {
    ".pem", ".key", ".p12", ".pfx", ".tfstate", ".tfplan",
    ".parquet", ".avro", ".orc", ".db", ".sqlite", ".sqlite3",
}


def is_protected_tracked_path(path: str) -> bool:
    """Return True when a tracked path must not enter the source delivery bundle."""
    normalized = path.replace("\\", "/")
    while normalized.startswith("./"):
        normalized = normalized[2:]
    parsed = PurePosixPath(normalized)
    name = parsed.name.lower()
    parts_list = [part.lower() for part in parsed.parts]
    parts = set(parts_list)

    # Keep the safe template, but block populated dotenv files.
    if name in _ALLOWED_ENV_EXAMPLES:
        return False
    if name.startswith(".env"):
        return True

    # Block Terraform, cloud credential and SSH working directories.
    if {".terraform", ".aws", ".ssh", "artifacts", "logs", ".tfstate.d"} & parts:
        return True

    # Do not bundle raw, processed or warehouse data, even when force-added to Git.
    if any(
        parts_list[index] == "data" and parts_list[index + 1] in {"raw", "processed", "warehouse"}
        for index in range(len(parts_list) - 1)
    ):
        return True

    # Block Terraform variable files that may contain credentials or account data.
    if name.endswith(".tfvars") or name.endswith(".tfvars.json"):
        return True

    # Block private-key material, Terraform state/plans, databases and generated datasets.
    if any(name.endswith(suffix) for suffix in _BLOCKED_SUFFIXES):
        return True
    if ".tfstate." in name:
        return True
    return False


def protected_tracked_paths(paths: list[str]) -> tuple[str, ...]:
    """Return every tracked path that violates the delivery-artifact safety policy."""
    return tuple(path for path in paths if is_protected_tracked_path(path))


def render_manifest(
    repository: str,
    ref: str,
    commit_sha: str,
    commit_timestamp: str,
    archive_name: str,
) -> str:
    """Render a stable text manifest for a source archive."""
    required = {
        "repository": repository,
        "ref": ref,
        "commit_timestamp": commit_timestamp,
        "archive_name": archive_name,
    }
    missing = [key for key, value in required.items() if not value.strip()]
    if missing:
        raise ValueError(f"manifest fields must not be blank: {', '.join(missing)}")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit_sha):
        raise ValueError("commit_sha must be a full hexadecimal Git object ID")
    if PurePosixPath(archive_name).name != archive_name:
        raise ValueError("archive_name must be a file name, not a path")

    return "\n".join([
        "Global Banking Group — source delivery manifest",
        f"repository={repository}",
        f"ref={ref}",
        f"commit={commit_sha}",
        f"commit_timestamp={commit_timestamp}",
        f"archive={archive_name}",
        "artifact_type=source-only; no deployment performed",
        "checksum=see the matching .sha256 sidecar file",
        "",
    ])


def main(argv: list[str] | None = None) -> int:
    """Read NUL-separated `git ls-files` paths and reject protected files."""
    args = argv if argv is not None else sys.argv[1:]
    if args != ["--check-paths"]:
        print("Usage: git ls-files -z | python -m global_banking_ci.artifacts --check-paths", file=sys.stderr)
        return 2

    raw_paths = sys.stdin.buffer.read().split(b"\0")
    paths = [item.decode("utf-8", errors="surrogateescape") for item in raw_paths if item]
    blocked = protected_tracked_paths(paths)
    if blocked:
        for path in blocked:
            print(f"BLOCKED: protected or generated tracked path: {path}", file=sys.stderr)
        return 1
    print(f"PASS: {len(paths)} tracked paths passed the delivery-artifact safety check.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""SemVer, manifest readiness and read-only Git release planning."""
from __future__ import annotations

import json
import re
from datetime import datetime
import subprocess
from pathlib import Path
from typing import Any

SEMVER_PATTERN = re.compile(
    r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-((?:0|[1-9][0-9]*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9][0-9]*|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)
SHA_PATTERN = re.compile(r"^[0-9a-f]{40}$")
SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")
REQUIRED_EVIDENCE = (
    "ci",
    "unit_integration_regression",
    "data_contracts",
    "data_quality_reconciliation",
    "security",
    "performance",
    "uat",
    "infrastructure",
)
REQUIRED_APPROVALS = (
    "release_manager",
    "platform_owner",
    "data_product_owner",
    "security_owner",
)


def is_semver(version: str) -> bool:
    """Return True only for valid SemVer 2.0.0 identifiers."""
    return isinstance(version, str) and SEMVER_PATTERN.fullmatch(version) is not None


def _non_empty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_utc_timestamp(value: Any) -> bool:
    if not isinstance(value, str) or not value.endswith("Z"):
        return False
    try:
        parsed = datetime.fromisoformat(value[:-1] + "+00:00")
    except ValueError:
        return False
    return parsed.utcoffset() is not None and parsed.utcoffset().total_seconds() == 0


def _populated_component(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip()) and "REPLACE_" not in value
    if isinstance(value, dict):
        return all(
            isinstance(key, str) and bool(key.strip()) and _populated_component(item)
            for key, item in value.items()
        )
    return False


def validate_manifest(manifest: Any, require_ready: bool = True) -> list[str]:
    """Return validation errors. With require_ready=True, enforce release gates."""
    errors: list[str] = []
    if not isinstance(manifest, dict):
        return ["Manifest root must be a JSON object."]

    release = manifest.get("release")
    source = manifest.get("source")
    components = manifest.get("components")
    artifacts = manifest.get("artifacts")
    evidence = manifest.get("evidence")
    approvals = manifest.get("approvals")
    operations = manifest.get("operations")

    if manifest.get("manifest_version") != 1:
        errors.append("manifest_version must be 1.")
    if not isinstance(release, dict):
        errors.append("release must be an object.")
        release = {}
    if not is_semver(release.get("version", "")):
        errors.append("release.version must be valid SemVer 2.0.0.")
    if release.get("channel") not in {"stable", "prerelease", "hotfix"}:
        errors.append("release.channel must be stable, prerelease, or hotfix.")
    if release.get("status") not in {"candidate", "approved", "published", "withdrawn", "superseded"}:
        errors.append("release.status is invalid.")
    elif require_ready and release.get("status") not in {"approved", "published"}:
        errors.append("release.status must be approved or published for release readiness.")
    version_value = release.get("version", "")
    has_prerelease = isinstance(version_value, str) and "-" in version_value.split("+", 1)[0]
    if release.get("channel") == "prerelease" and not has_prerelease:
        errors.append("release.channel prerelease requires a SemVer pre-release identifier.")
    if release.get("channel") in {"stable", "hotfix"} and has_prerelease:
        errors.append("stable/hotfix channel cannot use a SemVer pre-release identifier.")
    if not _valid_utc_timestamp(release.get("created_at_utc")):
        errors.append("release.created_at_utc must be an ISO-8601 UTC timestamp ending in Z.")

    if not isinstance(source, dict):
        errors.append("source must be an object.")
        source = {}
    if not _non_empty(source.get("repository")):
        errors.append("source.repository is required.")
    if not SHA_PATTERN.fullmatch(str(source.get("git_commit", ""))):
        errors.append("source.git_commit must be a full 40-character lowercase Git SHA.")
    if source.get("branch") != "main":
        errors.append("source.branch must be main for the standard release path.")

    if not isinstance(components, dict):
        errors.append("components must be an object.")
        components = {}
    component_keys = ("application", "pipelines", "data_contracts", "schemas", "infrastructure", "data_quality_rules", "models", "configuration")
    for key in component_keys:
        if key not in components:
            errors.append(f"components.{key} is required.")
        elif not _populated_component(components[key]):
            errors.append(f"components.{key} must contain populated version identifiers or an explicit not-versioned value.")
    if not isinstance(artifacts, list) or not artifacts:
        errors.append("artifacts must contain at least one release artifact.")
        artifacts = []
    for index, artifact in enumerate(artifacts):
        if not isinstance(artifact, dict):
            errors.append(f"artifacts[{index}] must be an object.")
            continue
        for field in ("name", "uri"):
            if not _non_empty(artifact.get(field)) or "REPLACE_" in str(artifact.get(field)):
                errors.append(f"artifacts[{index}].{field} must be populated.")
        if not SHA256_PATTERN.fullmatch(str(artifact.get("sha256", ""))):
            errors.append(f"artifacts[{index}].sha256 must be a full 64-character lowercase SHA-256 digest.")

    if not isinstance(evidence, dict):
        errors.append("evidence must be an object.")
        evidence = {}
    for key in REQUIRED_EVIDENCE:
        record = evidence.get(key)
        if not isinstance(record, dict):
            errors.append(f"evidence.{key} is required.")
            continue
        if record.get("status") not in {"passed", "not_applicable"}:
            errors.append(f"evidence.{key}.status must be passed or not_applicable.")
        if not _non_empty(record.get("reference")) or "REPLACE_" in str(record.get("reference")):
            errors.append(f"evidence.{key}.reference must point to durable evidence or explain non-applicability.")

    if not isinstance(approvals, dict):
        errors.append("approvals must be an object.")
        approvals = {}
    for role in REQUIRED_APPROVALS:
        record = approvals.get(role)
        if not isinstance(record, dict):
            errors.append(f"approvals.{role} is required.")
            continue
        if record.get("status") != "approved":
            errors.append(f"approvals.{role}.status must be approved.")
        if not _non_empty(record.get("identity")):
            errors.append(f"approvals.{role}.identity must identify the actual approver.")
        if not _valid_utc_timestamp(record.get("approved_at_utc")):
            errors.append(f"approvals.{role}.approved_at_utc must be an ISO-8601 UTC timestamp ending in Z.")

    if not isinstance(operations, dict):
        errors.append("operations must be an object.")
        operations = {}
    for key in ("migration_plan", "rollback_plan", "runbook", "monitoring_plan"):
        value = operations.get(key)
        if not _non_empty(value) or "REPLACE_" in str(value):
            errors.append(f"operations.{key} must reference a real plan/runbook or state a justified not-applicable reason.")

    if not require_ready and errors:
        return errors
    return errors


def _git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=root, text=True, capture_output=True, check=False
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or result.stdout.strip()
        raise RuntimeError(f"git {' '.join(args)} failed: {detail}")
    return result.stdout.strip()


def find_repo_root(start: Path | None = None) -> Path:
    """Find the Git repository root from this file or a supplied directory."""
    current = (start or Path.cwd()).resolve()
    output = _git(current, "rev-parse", "--show-toplevel")
    return Path(output).resolve()


def plan_release(version: str, root: Path | None = None) -> dict[str, str]:
    """Perform read-only preflight checks. Never creates a tag or changes files."""
    if not is_semver(version):
        raise ValueError(f"Invalid SemVer version: {version!r}")
    repo = find_repo_root(root)
    branch = _git(repo, "branch", "--show-current")
    if branch != "main":
        raise RuntimeError(f"Release planning requires branch 'main'; current branch is {branch!r}.")
    if _git(repo, "status", "--porcelain"):
        raise RuntimeError("Working tree is not clean. Commit or safely discard changes before release planning.")
    commit = _git(repo, "rev-parse", "HEAD")
    remote_main = _git(repo, "rev-parse", "origin/main")
    if commit != remote_main:
        raise RuntimeError("Local main does not equal fetched origin/main. Fetch and fast-forward before planning.")
    tag = f"v{version}"
    if _git(repo, "tag", "--list", tag):
        raise RuntimeError(f"Tag {tag} already exists locally. Release tags are never reused.")
    remote_tags = _git(repo, "ls-remote", "--tags", "origin", f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}")
    if remote_tags:
        raise RuntimeError(f"Tag {tag} already exists on origin. Release tags are never reused.")
    return {
        "repository": str(repo),
        "branch": branch,
        "commit": commit,
        "tag": tag,
        "version": version,
        "action": "DRY RUN ONLY — no tag, GitHub Release, artifact or deployment was created.",
    }


def load_manifest(path: Path) -> Any:
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc

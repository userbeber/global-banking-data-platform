"""Validate deployment evidence and enforce environment promotion safeguards."""

# Import standard-library tools for timestamps, regular expressions and typing.
from __future__ import annotations

from datetime import datetime, timezone
import re
from typing import Any

# Define the supported environments for deployment evidence.
ALLOWED_ENVIRONMENTS = {"local", "development", "staging", "production"}

# Define deployment modes supported by the manifest policy.
ALLOWED_MODES = {"docker-compose-and-host-python", "approved-cloud-deployment"}

# Define the allowed final deployment outcomes.
ALLOWED_OUTCOMES = {"pending", "succeeded", "failed", "rolled_back"}

# Define the allowed component and validation states.
ALLOWED_STATES = {"pending", "passed", "failed", "skipped", "healthy", "not-deployed"}

# Require a full, lowercase or uppercase 40-character Git commit SHA.
FULL_COMMIT_RE = re.compile(r"^[0-9a-fA-F]{40}$")

# Require a SHA-256 digest encoded as 64 hexadecimal characters.
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")

# Require a complete Semantic Version, including optional prerelease/build metadata.
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)

# Define the expected local data volumes.
LOCAL_REQUIRED_VOLUMES = {
    "seaweedfs": "gbg-seaweedfs-data",
    "redpanda": "gbg-redpanda-data",
}

# Define field names that must never appear in a deployment manifest.
FORBIDDEN_KEY_PARTS = {
    "password", "secret", "token", "private_key", "access_key", "credential"
}


def _is_nonempty_string(value: Any) -> bool:
    """Return true only for a nonblank string."""
    return isinstance(value, str) and bool(value.strip())


def _find_forbidden_fields(value: Any, prefix: str = "") -> list[str]:
    """Find credential-like object keys recursively without echoing their values."""
    findings: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            key_text = str(key).lower()
            path = f"{prefix}.{key}" if prefix else str(key)
            if any(part in key_text for part in FORBIDDEN_KEY_PARTS):
                findings.append(path)
            findings.extend(_find_forbidden_fields(child, path))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            findings.extend(_find_forbidden_fields(child, f"{prefix}[{index}]"))
    return findings


def _valid_utc_timestamp(value: Any) -> bool:
    """Accept ISO-8601 timestamps only when they explicitly represent UTC."""
    if not _is_nonempty_string(value):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset().total_seconds() == 0


def validate_deployment_manifest(manifest: Any) -> list[str]:
    """Return validation errors; an empty list means the manifest is valid."""
    errors: list[str] = []

    # Require a JSON object at the root of the deployment manifest.
    if not isinstance(manifest, dict):
        return ["Deployment manifest root must be a JSON object."]

    # Reject credential-like keys at every nesting level.
    forbidden = _find_forbidden_fields(manifest)
    if forbidden:
        errors.append("Credential-like fields are forbidden: " + ", ".join(forbidden))

    # Validate the manifest schema version.
    if manifest.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'.")

    # Validate deployment identity and environment.
    for field in ("deployment_id", "deployment_mode", "release_version"):
        if not _is_nonempty_string(manifest.get(field)):
            errors.append(f"{field} must be a non-empty string.")
    if not isinstance(manifest.get("release_version"), str) or not SEMVER_RE.fullmatch(
        manifest.get("release_version", "")
    ):
        errors.append("release_version must follow Semantic Versioning.")

    environment = manifest.get("environment")
    if environment not in ALLOWED_ENVIRONMENTS:
        errors.append("environment must be local, development, staging or production.")

    # Validate the deployment mode and keep local Compose specific to local deployment.
    mode = manifest.get("deployment_mode")
    if mode not in ALLOWED_MODES:
        errors.append("deployment_mode is not supported by the deployment policy.")
    if environment == "local" and mode != "docker-compose-and-host-python":
        errors.append("local environment requires docker-compose-and-host-python mode.")
    if environment != "local" and mode == "docker-compose-and-host-python":
        errors.append("docker-compose-and-host-python mode is restricted to the local environment.")

    # Validate source provenance using a full commit SHA.
    if not isinstance(manifest.get("git_commit"), str) or not FULL_COMMIT_RE.fullmatch(
        manifest.get("git_commit", "")
    ):
        errors.append("git_commit must contain a full 40-character commit SHA.")

    # Validate the UTC deployment timestamp.
    if not _valid_utc_timestamp(manifest.get("deployed_at_utc")):
        errors.append("deployed_at_utc must be an ISO-8601 UTC timestamp.")

    # Validate the deployment outcome.
    outcome = manifest.get("outcome")
    if outcome not in ALLOWED_OUTCOMES:
        errors.append("outcome must be pending, succeeded, failed or rolled_back.")

    # Validate deployment components and their reported states.
    components = manifest.get("components")
    if not isinstance(components, dict) or not components:
        errors.append("components must be a non-empty object.")
    else:
        for component_name, component in components.items():
            if not isinstance(component, dict):
                errors.append(f"components.{component_name} must be an object.")
                continue
            state = component.get("status")
            if state not in ALLOWED_STATES:
                errors.append(f"components.{component_name}.status is invalid.")
        if environment == "local":
            for service_name, expected_volume in LOCAL_REQUIRED_VOLUMES.items():
                service = components.get(service_name)
                if not isinstance(service, dict) or service.get("volume") != expected_volume:
                    errors.append(f"Local components.{service_name}.volume must be {expected_volume}.")

    # Validate deployment verification statuses.
    validation = manifest.get("validation")
    required_checks = ("unit_tests", "compose_config", "infrastructure_health", "pipeline_smoke")
    if not isinstance(validation, dict):
        errors.append("validation must be an object.")
    else:
        for check_name in required_checks:
            state = validation.get(check_name)
            if state not in ALLOWED_STATES:
                errors.append(f"validation.{check_name} is missing or invalid.")
        if outcome == "succeeded":
            for check_name in required_checks:
                if validation.get(check_name) != "passed":
                    errors.append(f"A succeeded deployment requires validation.{check_name}='passed'.")

    # Enforce the local environment's persistence boundary.
    if environment == "local":
        persistence = manifest.get("persistence_safety")
        if not isinstance(persistence, dict):
            errors.append("persistence_safety must be an object.")
        else:
            if persistence.get("postgres_touched") is not False:
                errors.append("Local deployment evidence must assert postgres_touched=false.")
            if persistence.get("named_volumes_deleted") is not False:
                errors.append("Local deployment evidence must assert named_volumes_deleted=false.")

    # Require a documented rollback strategy for every deployment outcome.
    rollback = manifest.get("rollback")
    if not isinstance(rollback, dict) or not _is_nonempty_string(rollback.get("strategy")):
        errors.append("rollback.strategy must be a non-empty string.")

    # Enforce immutable-artifact and approval controls for non-local environments.
    if environment in {"development", "staging", "production"}:
        if not isinstance(manifest.get("artifact_sha256"), str) or not SHA256_RE.fullmatch(
            manifest.get("artifact_sha256", "")
        ):
            errors.append("Non-local deployment requires a full SHA-256 artifact digest.")
        approvals = manifest.get("approvals")
        if not isinstance(approvals, dict):
            errors.append("Non-local deployment requires an approvals object.")
        else:
            for role in ("release_manager", "operations_owner"):
                if approvals.get(role) != "approved":
                    errors.append(f"Non-local deployment requires approvals.{role}='approved'.")

    return errors

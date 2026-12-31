#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
COMPOSE_DIR="${REPO_ROOT}/infra/local"
EXPECTED_PROJECT="global-banking-local-infrastructure"

# Require Docker and Python for container and endpoint checks.
for command_name in docker python3; do
    if ! command -v "${command_name}" >/dev/null 2>&1; then
        echo "ERROR: Required command is unavailable: ${command_name}" >&2
        exit 1
    fi
done

# Verify that a specific service container is running.
require_running_container() {
    local container_name="$1"
    if ! docker ps --filter "name=^${container_name}$" --filter 'status=running' --format '{{.Names}}' | grep -qx "${container_name}"; then
        echo "ERROR: ${container_name} is not running." >&2
        exit 1
    fi
}

# Check the Redpanda and SeaweedFS containers individually.
require_running_container "gbg-redpanda"
require_running_container "gbg-seaweedfs"

# Verify that both containers still belong to the expected Compose project and retain their volumes.
verify_container_mount() {
    local container_name="$1"
    local expected_service="$2"
    local mount_path="$3"
    local expected_volume="$4"
    local actual_project
    local actual_service
    local actual_volume

    actual_project="$(docker inspect --format '{{ index .Config.Labels "com.docker.compose.project" }}' "${container_name}")"
    actual_service="$(docker inspect --format '{{ index .Config.Labels "com.docker.compose.service" }}' "${container_name}")"
    actual_volume="$(docker inspect --format "{{range .Mounts}}{{if eq .Destination \"${mount_path}\"}}{{.Name}}{{end}}{{end}}" "${container_name}")"

    if [[ "${actual_project}" != "${EXPECTED_PROJECT}" || "${actual_service}" != "${expected_service}" ]]; then
        echo "ERROR: Unexpected Compose ownership for ${container_name}." >&2
        exit 1
    fi
    if [[ "${actual_volume}" != "${expected_volume}" ]]; then
        echo "ERROR: ${container_name} is not mounted on ${expected_volume}." >&2
        exit 1
    fi
    echo "PASS: ${container_name} uses ${expected_volume}"
}

# Confirm the SeaweedFS named data volume is still attached.
verify_container_mount "gbg-seaweedfs" "seaweedfs" "/data" "gbg-seaweedfs-data"

# Confirm the Redpanda named data volume is still attached.
verify_container_mount "gbg-redpanda" "redpanda" "/var/lib/redpanda/data" "gbg-redpanda-data"

# Ask Redpanda for its live cluster state.
docker exec gbg-redpanda rpk cluster info >/dev/null
echo "PASS: Redpanda cluster responds"

# Check that the local S3-compatible endpoint accepts TCP connections.
python3 - <<'PY'
# Import the standard-library socket client.
import socket

# Connect to the loopback-only SeaweedFS S3 endpoint.
with socket.create_connection(("127.0.0.1", 8333), timeout=5):
    print("PASS: SeaweedFS S3 endpoint accepts TCP connections")
PY

# Display Compose status for only the two deployed services.
cd "${COMPOSE_DIR}"
docker compose --profile storage --profile streaming ps seaweedfs redpanda

echo "STAGE 21 LOCAL INFRASTRUCTURE VERIFICATION: PASS"

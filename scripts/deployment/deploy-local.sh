#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
COMPOSE_DIR="${REPO_ROOT}/infra/local"
ENV_FILE="${COMPOSE_DIR}/.env"
EXPECTED_PROJECT="global-banking-local-infrastructure"

# Fail if a required executable is not available.
for command_name in docker python3 stat; do
    if ! command -v "${command_name}" >/dev/null 2>&1; then
        echo "ERROR: Required command is unavailable: ${command_name}" >&2
        exit 1
    fi
done

# Require the existing private local environment file without printing its contents.
if [[ ! -f "${ENV_FILE}" ]]; then
    echo "ERROR: ${ENV_FILE} is missing. Do not create or populate it from this package." >&2
    exit 1
fi

# Reject group/other permission bits and require owner-read permission.
ENV_MODE="$(stat -c '%a' "${ENV_FILE}")"
if (( (8#${ENV_MODE} & 8#400) == 0 || (8#${ENV_MODE} & 8#077) != 0 )); then
    echo "ERROR: infra/local/.env must be owner-readable and inaccessible to group/other users." >&2
    echo "Review permissions locally; this script will not read or change its contents." >&2
    exit 1
fi

# Require a reachable Docker daemon.
if ! docker info >/dev/null 2>&1; then
    echo "ERROR: Docker Engine is not reachable from this WSL2 session." >&2
    exit 1
fi

# Validate both Stage 15 profiles without changing any container or volume.
cd "${COMPOSE_DIR}"
docker compose --profile storage config --quiet
docker compose --profile streaming config --quiet

# Require the original Stage 15 persistent volumes before starting services.
for volume_name in gbg-seaweedfs-data gbg-redpanda-data; do
    if ! docker volume inspect "${volume_name}" >/dev/null 2>&1; then
        echo "ERROR: Required persistent volume is missing: ${volume_name}" >&2
        echo "Deployment stopped to avoid silently creating an empty replacement volume." >&2
        exit 1
    fi
done

# Check that existing named containers belong to the expected Compose project and mount.
check_existing_container() {
    local container_name="$1"
    local compose_service="$2"
    local mount_path="$3"
    local expected_volume="$4"
    local container_id
    local actual_project
    local actual_service
    local actual_volume

    # Return safely when Compose has not created this container yet.
    container_id="$(docker ps -aq --filter "name=^${container_name}$" --format '{{.ID}}' | sed -n '1p')"
    if [[ -z "${container_id}" ]]; then
        return 0
    fi

    # Read non-secret Docker ownership metadata for the existing container.
    actual_project="$(docker inspect --format '{{ index .Config.Labels "com.docker.compose.project" }}' "${container_id}")"
    actual_service="$(docker inspect --format '{{ index .Config.Labels "com.docker.compose.service" }}' "${container_id}")"
    actual_volume="$(docker inspect --format "{{range .Mounts}}{{if eq .Destination \"${mount_path}\"}}{{.Name}}{{end}}{{end}}" "${container_id}")"

    # Refuse to touch a same-named container owned by another Compose project.
    if [[ "${actual_project}" != "${EXPECTED_PROJECT}" || "${actual_service}" != "${compose_service}" ]]; then
        echo "ERROR: Existing ${container_name} has unexpected Compose ownership." >&2
        echo "Expected project/service: ${EXPECTED_PROJECT}/${compose_service}" >&2
        exit 1
    fi

    # Refuse to start a container attached to a different data volume.
    if [[ "${actual_volume}" != "${expected_volume}" ]]; then
        echo "ERROR: Existing ${container_name} is not mounted on ${expected_volume}." >&2
        echo "Expected mount ${mount_path}; observed volume '${actual_volume}'." >&2
        exit 1
    fi
}

# Protect the existing SeaweedFS data volume and container identity.
check_existing_container "gbg-seaweedfs" "seaweedfs" "/data" "gbg-seaweedfs-data"

# Protect the existing Redpanda data volume and container identity.
check_existing_container "gbg-redpanda" "redpanda" "/var/lib/redpanda/data" "gbg-redpanda-data"

# Start only the two named Stage 15 services and prohibit automatic container recreation.
docker compose --profile storage --profile streaming up -d --no-recreate seaweedfs redpanda

# Report the service state without exposing environment values.
docker compose --profile storage --profile streaming ps seaweedfs redpanda

echo "STAGE 21 LOCAL INFRASTRUCTURE DEPLOYMENT: COMMAND COMPLETED"
echo "Next: bash scripts/deployment/verify-local.sh"
echo "PostgreSQL and all named persistent volumes were left outside destructive operations."

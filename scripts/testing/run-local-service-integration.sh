#!/usr/bin/env bash
set -euo pipefail

# Require an explicit acknowledgement because the existing demo writes synthetic events and objects.
if [[ "${STAGE19_CONFIRM_LOCAL_DATA_WRITES:-}" != 'YES' ]]; then
    echo 'ERROR: this exercise writes synthetic records to local Kafka/S3-compatible storage.' >&2
    echo 'Review the script, then re-run with STAGE19_CONFIRM_LOCAL_DATA_WRITES=YES.' >&2
    exit 2
fi

# Resolve the repository root and move to it.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT"

# Require the project's active virtual environment.
if [[ -z "${VIRTUAL_ENV:-}" ]]; then
    echo 'ERROR: activate .venv before running the local integration test.' >&2
    exit 1
fi

# Confirm the ignored local environment file exists without reading or printing it.
if [[ ! -f infra/local/.env ]]; then
    echo 'ERROR: infra/local/.env is missing; no service test was started.' >&2
    exit 1
fi

# Require the existing Redpanda and SeaweedFS containers to be running; do not start them here.
for container_name in gbg-redpanda gbg-seaweedfs; do
    if ! docker ps --filter "name=^${container_name}$" --filter 'status=running' --format '{{.Names}}' | grep -qx "$container_name"; then
        echo "ERROR: expected existing container is not running: ${container_name}" >&2
        echo 'Start/review services through the established Stage 15 runbook separately.' >&2
        exit 1
    fi
done

# Run the bounded existing synthetic Stage 16 demo. It does not touch PostgreSQL.
bash scripts/pipeline/run-stage16-demo.sh

echo 'STAGE 19 LOCAL SERVICE INTEGRATION: PASS'

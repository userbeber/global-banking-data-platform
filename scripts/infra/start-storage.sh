#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

# Move into the Compose directory so the local .env file is discovered.
cd "${REPO_ROOT}/infra/local"

# Require the private local environment file before starting storage.
if [[ ! -f ".env" ]]; then
    echo "ERROR: infra/local/.env is missing. Follow README_STAGE_15.md."
    exit 1
fi

# Validate the storage profile without changing running containers.
docker compose --profile storage config --quiet

# Start only SeaweedFS; do not start or modify PostgreSQL or Redpanda.
docker compose --profile storage up -d seaweedfs

# Display the storage service status.
docker compose --profile storage ps seaweedfs

# Print the local S3-compatible endpoint.
echo "SeaweedFS S3 endpoint: http://127.0.0.1:8333"

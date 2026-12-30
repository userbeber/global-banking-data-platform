#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

# Move into the Compose directory.
cd "${REPO_ROOT}/infra/local"

# Stop Stage 15 containers without removing containers, networks or volumes.
docker compose --profile storage --profile streaming stop

# Explicitly explain that named volumes and PostgreSQL were not removed.
echo "Stage 15 containers stopped. Named volumes were preserved."
echo "The existing bank-postgres container and bank-postgres-data volume were not targeted."

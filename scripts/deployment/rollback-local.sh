#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Require an explicit acknowledgement before stopping the local services.
if [[ "${1:-}" != "--confirm-stop-local-services" ]]; then
    echo "Usage: $0 --confirm-stop-local-services" >&2
    echo "This stops only SeaweedFS and Redpanda. It preserves containers and volumes." >&2
    exit 2
fi

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "${REPO_ROOT}/infra/local"

# Stop only the two named Stage 15 deployment services; do not remove their containers or volumes.
docker compose --profile storage --profile streaming stop seaweedfs redpanda

echo "STAGE 21 LOCAL STOP: PASS"
echo "Containers and named volumes were preserved; PostgreSQL was not targeted."
echo "Resume with: bash scripts/deployment/deploy-local.sh"

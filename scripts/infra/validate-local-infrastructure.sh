#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

# Move into the local Compose directory.
cd "${REPO_ROOT}/infra/local"

# Verify both Compose profiles can be rendered with the local configuration.
docker compose --profile storage config --quiet
docker compose --profile streaming config --quiet
echo "PASS: Docker Compose profiles are valid"

# Verify the existing PostgreSQL container is running without changing it.
if docker ps --filter "name=^bank-postgres$" --filter "status=running" --format '{{.Names}}' | grep -qx 'bank-postgres'; then
    echo "PASS: existing bank-postgres container is running"
else
    echo "WARNING: bank-postgres is not reported as running; investigate before changing it"
fi

# Verify SeaweedFS only when its container exists and is running.
if docker ps --filter "name=^gbg-seaweedfs$" --filter "status=running" --format '{{.Names}}' | grep -qx 'gbg-seaweedfs'; then
    # Test that the S3 endpoint accepts a TCP connection.
    python3 - <<'PY'
# Import the standard-library socket module.
import socket

# Attempt a short TCP connection to the local S3 endpoint.
with socket.create_connection(("127.0.0.1", 8333), timeout=5):
    print("PASS: SeaweedFS S3 endpoint accepts TCP connections")
PY
fi

# Verify Redpanda only when its container exists and is running.
if docker ps --filter "name=^gbg-redpanda$" --filter "status=running" --format '{{.Names}}' | grep -qx 'gbg-redpanda'; then
    # Query the broker from inside its own container.
    docker exec gbg-redpanda rpk cluster info
    echo "PASS: Redpanda broker responds"
fi

# Display current Stage 15 Compose service status.
docker compose --profile storage --profile streaming ps

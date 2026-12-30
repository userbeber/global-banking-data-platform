#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

# Move into the Compose directory.
cd "${REPO_ROOT}/infra/local"

# Validate the streaming profile before starting the broker.
docker compose --profile streaming config --quiet

# Start only Redpanda; do not start or modify PostgreSQL or SeaweedFS.
docker compose --profile streaming up -d redpanda

# Retry the broker health query for a bounded period.
for attempt in $(seq 1 30); do
    if docker exec gbg-redpanda rpk cluster info >/dev/null 2>&1; then
        echo "Redpanda cluster health: PASS"
        echo "Kafka API endpoint: localhost:19092"
        echo "Schema Registry endpoint: http://127.0.0.1:18081"
        exit 0
    fi

    # Wait briefly before retrying the broker health query.
    sleep 2
done

# Print recent logs if the broker does not become ready.
docker compose --profile streaming logs --tail=100 redpanda

# Exit with an error without deleting any broker data.
echo "ERROR: Redpanda did not become ready within the validation window."
exit 1

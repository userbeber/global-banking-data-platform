#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Resolve the repository root relative to this script.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"

# Move into the repository root.
cd "${REPO_ROOT}"

# Require the existing project virtual environment to be active.
if [[ -z "${VIRTUAL_ENV:-}" ]]; then
    echo "ERROR: Activate .venv before running the Stage 16 demo."
    echo "Use: source .venv/bin/activate"
    exit 1
fi

# Verify that the required ignored local environment file exists.
if [[ ! -f "infra/local/.env" ]]; then
    echo "ERROR: infra/local/.env is missing."
    exit 1
fi

# Verify that Redpanda and SeaweedFS containers are running.
for container_name in gbg-redpanda gbg-seaweedfs; do
    if ! docker ps --filter "name=^${container_name}$" --filter "status=running" --format '{{.Names}}' | grep -qx "${container_name}"; then
        echo "ERROR: Required container is not running: ${container_name}"
        exit 1
    fi
done

# Prepare the Stage 16 Kafka topic.
bash scripts/pipeline/prepare-topic.sh

# Validate and publish the Stage 12 fixture.
python scripts/pipeline/publish_payment_event.py \
    --fixture data/contracts/examples/payment-event-v1-valid.json

# Run a bounded consumer that waits briefly for the published event.
python scripts/pipeline/run_payment_pipeline.py \
    --max-messages 1 \
    --idle-timeout-seconds 20

# Verify local Parquet and remote S3 outputs.
python scripts/pipeline/verify_latest_run.py

# Report successful end-to-end execution.
echo "STAGE 16 END-TO-END DEMO: PASS"

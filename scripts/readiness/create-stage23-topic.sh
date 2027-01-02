#!/usr/bin/env bash
# Create only the isolated Stage 23 topic. Never changes Stage 16 topic settings.
set -euo pipefail

EXPECTED_TOPIC="global-banking.payment.events.stage23.v1"
CONTAINER_NAME="gbg-redpanda"

if [[ $# -ne 1 || "$1" != "--confirm-create" ]]; then
    echo "Usage: $0 --confirm-create" >&2
    echo "This creates only ${EXPECTED_TOPIC}; it does not publish records." >&2
    exit 2
fi

if ! docker ps --filter "name=^${CONTAINER_NAME}$" --filter "status=running" --format '{{.Names}}' | grep -qx "${CONTAINER_NAME}"; then
    echo "ERROR: ${CONTAINER_NAME} is not running." >&2
    exit 1
fi

if docker exec "${CONTAINER_NAME}" rpk topic list | awk 'NR > 1 {print $1}' | grep -Fxq "${EXPECTED_TOPIC}"; then
    echo "INFO: Stage 23 topic already exists; no topic changes made."
else
    docker exec "${CONTAINER_NAME}" rpk topic create "${EXPECTED_TOPIC}" --partitions 1 --replicas 1
fi

echo "=== STAGE 23 TOPIC CONFIGURATION ==="
docker exec "${CONTAINER_NAME}" rpk topic describe "${EXPECTED_TOPIC}" -c

echo "=== STAGE 23 TOPIC PARTITIONS ==="
docker exec "${CONTAINER_NAME}" rpk topic describe "${EXPECTED_TOPIC}" -p

echo "PASS: Stage 23 topic exists. Verify message.timestamp.type is CreateTime before publishing."

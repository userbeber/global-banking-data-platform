#!/usr/bin/env bash
# Stop on errors, undefined variables and failed pipeline commands.
set -euo pipefail

# Define the local Redpanda container.
CONTAINER_NAME="gbg-redpanda"

# Define the Stage 16 payment event topic.
TOPIC="${KAFKA_PAYMENT_TOPIC:-global-banking.payment.events.v1}"

# Verify the broker container is running.
if ! docker ps --filter "name=^${CONTAINER_NAME}$" --filter "status=running" --format '{{.Names}}' | grep -qx "${CONTAINER_NAME}"; then
    echo "ERROR: Redpanda container is not running."
    exit 1
fi

# Check whether the Stage 16 topic already exists.
if docker exec "${CONTAINER_NAME}" rpk topic list | awk 'NR > 1 {print $1}' | grep -Fxq "${TOPIC}"; then
    echo "INFO: Topic already exists: ${TOPIC}"
else
    # Create a small one-partition, one-replica local topic.
    docker exec "${CONTAINER_NAME}" rpk topic create "${TOPIC}" --partitions 1 --replicas 1
fi

# Display the topic configuration.
docker exec "${CONTAINER_NAME}" rpk topic describe "${TOPIC}"

# Report topic preparation success.
echo "PASS: Stage 16 payment topic is ready"

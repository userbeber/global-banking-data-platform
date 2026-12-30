#!/usr/bin/env python3
"""Validate and publish the Stage 12 synthetic payment-event fixture."""

# Import standard-library modules for arguments, JSON, paths and timing.
import argparse
import json
import sys
from pathlib import Path

# Add the repository source directory to Python's import path.
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

# Import the local pipeline modules.
from global_banking_pipeline.contract import validate_payment_event
from global_banking_pipeline.settings import load_settings

# Import the Confluent Kafka producer client.
from confluent_kafka import Producer


# Define the command-line interface.
def parse_args():
    # Create the argument parser.
    parser = argparse.ArgumentParser(
        description="Publish one Stage 12 contract-valid synthetic payment event."
    )

    # Allow an alternate fixture path for approved synthetic tests.
    parser.add_argument(
        "--fixture",
        default=str(ROOT / "data/contracts/examples/payment-event-v1-valid.json"),
    )

    # Return the parsed command-line arguments.
    return parser.parse_args()


# Publish the payment event to the Stage 16 topic.
def main() -> int:
    # Read the command-line arguments.
    args = parse_args()

    # Load local infrastructure settings.
    settings = load_settings(ROOT)

    # Resolve the source fixture path.
    fixture_path = Path(args.fixture).resolve()

    # Read the synthetic payment event.
    with fixture_path.open("r", encoding="utf-8") as source:
        event = json.load(source)

    # Validate the event against the authoritative Stage 12 v1 schema.
    validate_payment_event(event, settings.schema_path)

    # Read the event identifier for Kafka partition-key stability.
    event_id = str(event["event_id"])

    # Create a delivery result list for the asynchronous producer callback.
    delivery_results = []

    # Define the delivery callback.
    def on_delivery(error, message):
        # Store broker delivery information without printing the event.
        delivery_results.append((error, message))

    # Configure the Kafka producer for acknowledged idempotent writes.
    producer = Producer(
        {
            "bootstrap.servers": settings.kafka_bootstrap_servers,
            "client.id": "global-banking-stage16-payment-producer",
            "acks": "all",
            "enable.idempotence": True,
            "compression.type": "lz4",
            "linger.ms": 10,
        }
    )

    # Serialize the event to compact UTF-8 JSON.
    event_bytes = json.dumps(
        event, separators=(",", ":"), sort_keys=True
    ).encode("utf-8")

    # Publish with event ID as key and explicit content/contract headers.
    producer.produce(
        topic=settings.kafka_topic,
        key=event_id.encode("utf-8"),
        value=event_bytes,
        headers=[
            ("content-type", b"application/json"),
            ("contract-version", b"v1"),
        ],
        on_delivery=on_delivery,
    )

    # Wait for the broker acknowledgement with a bounded timeout.
    remaining = producer.flush(15)

    # Fail if the producer still has messages queued.
    if remaining:
        raise RuntimeError(f"Kafka producer did not flush {remaining} message(s).")

    # Fail if no delivery callback was received.
    if not delivery_results:
        raise RuntimeError("Kafka delivery callback was not received.")

    # Read the first delivery result.
    delivery_error, delivered_message = delivery_results[0]

    # Fail when the broker rejected the event.
    if delivery_error is not None:
        raise RuntimeError(f"Kafka delivery failed: {delivery_error}")

    # Report successful publication using metadata only.
    print(
        "PASS: Payment event published "
        f"topic={delivered_message.topic()} "
        f"partition={delivered_message.partition()} "
        f"offset={delivered_message.offset()}"
    )

    # Return a successful process status.
    return 0


# Run the producer when executed directly.
if __name__ == "__main__":
    try:
        # Execute the main function.
        raise SystemExit(main())
    except Exception as exc:
        # Print the error message without printing credentials or payload.
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)

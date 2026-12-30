#!/usr/bin/env python3
"""Consume payment events, persist Bronze/Silver/Gold and then commit offsets."""

# Import standard-library modules for JSON, hashes, paths, time and arguments.
import argparse
import hashlib
import json
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

# Add the repository source directory to Python's import path.
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

# Import local pipeline modules.
from global_banking_pipeline.contract import validation_errors
from global_banking_pipeline.settings import load_settings
from global_banking_pipeline.storage import create_s3_client, put_bytes, put_file, put_json
from global_banking_pipeline.transform import build_parquet_outputs

# Import the Kafka consumer client.
from confluent_kafka import Consumer, KafkaError


# Define command-line arguments for a bounded local run.
def parse_args():
    # Create the command-line parser.
    parser = argparse.ArgumentParser(
        description="Run the local payment-event Bronze/Silver/Gold pipeline."
    )

    # Limit the number of source messages processed in this execution.
    parser.add_argument("--max-messages", type=int, default=1)

    # Set the maximum time to wait without receiving another message.
    parser.add_argument("--idle-timeout-seconds", type=int, default=20)

    # Return parsed arguments.
    return parser.parse_args()


# Return an ISO 8601 UTC timestamp with a stable timezone marker.
def utc_now() -> str:
    # Return the current UTC timestamp.
    return datetime.now(timezone.utc).isoformat()


# Return a short safe hash for an event ID without placing the ID in an object path.
def safe_event_hash(event_id: str) -> str:
    # Hash the event ID and return a short hexadecimal identifier.
    return hashlib.sha256(event_id.encode("utf-8")).hexdigest()[:24]


# Build a stable Bronze key from Kafka source coordinates.
def bronze_key(topic: str, partition: int, offset: int) -> str:
    # Return a deterministic object key for this source record.
    return (
        f"bronze/payments/topic={topic}/partition={partition}/"
        f"offset={offset}/event.json"
    )


# Build a stable Quarantine key from Kafka source coordinates.
def quarantine_key(topic: str, partition: int, offset: int) -> str:
    # Return a deterministic quarantine object key for this source record.
    return (
        f"quarantine/payments/topic={topic}/partition={partition}/"
        f"offset={offset}/rejection.json"
    )


# Poll a bounded number of Kafka records from the configured topic.
def poll_messages(consumer: Consumer, max_messages: int, idle_timeout: int):
    # Create the list of consumed messages.
    messages = []

    # Track when the latest message arrived.
    last_message_time = time.monotonic()

    # Continue until the maximum batch size is reached or the idle timeout expires.
    while len(messages) < max_messages:
        # Poll one message with a short wait.
        message = consumer.poll(1.0)

        # Continue polling when no message is available.
        if message is None:
            # Stop when the idle timeout is exceeded.
            if time.monotonic() - last_message_time >= idle_timeout:
                break
            continue

        # Check whether Kafka returned a partition or consumer error.
        if message.error():
            # Ignore partition EOF notifications.
            if message.error().code() == KafkaError._PARTITION_EOF:
                continue

            # Stop on other Kafka errors.
            raise RuntimeError(f"Kafka consumer error: {message.error()}")

        # Store the valid message for durable processing.
        messages.append(message)

        # Reset the idle timer after receiving a record.
        last_message_time = time.monotonic()

    # Return the bounded message batch.
    return messages


# Persist a rejected message and its validation reasons to Quarantine.
def quarantine_message(
    s3_client,
    settings,
    message,
    raw_value: bytes,
    reasons: list[str],
    run_id: str,
) -> str:
    # Define the quarantine object key using stable Kafka source coordinates.
    key = quarantine_key(message.topic(), message.partition(), message.offset())

    # Build a rejection envelope without credentials.
    rejection = {
        "pipeline_run_id": run_id,
        "source_topic": message.topic(),
        "source_partition": message.partition(),
        "source_offset": message.offset(),
        "rejected_at_utc": utc_now(),
        "validation_errors": reasons,
        "raw_value_utf8": raw_value.decode("utf-8", errors="replace"),
    }

    # Persist the rejection envelope before acknowledging the message.
    put_json(
        s3_client,
        settings.s3_bucket,
        key,
        rejection,
        metadata={"pipeline-run-id": run_id, "record-status": "quarantined"},
    )

    # Return the object key for manifest evidence.
    return key


# Run the pipeline from Kafka to S3 and DuckDB.
def main() -> int:
    # Parse the run arguments.
    args = parse_args()

    # Reject invalid batch settings before connecting to services.
    if args.max_messages < 1 or args.idle_timeout_seconds < 1:
        raise ValueError("max-messages and idle-timeout-seconds must be positive.")

    # Load the Stage 15 local credentials and service settings.
    settings = load_settings(ROOT)

    # Verify the Stage 12 schema is present before consuming data.
    if not settings.schema_path.is_file():
        raise FileNotFoundError(f"Stage 12 schema not found: {settings.schema_path}")

    # Create the local S3 client.
    s3_client = create_s3_client(settings)

    # Verify that the configured bucket exists before polling Kafka.
    s3_client.head_bucket(Bucket=settings.s3_bucket)

    # Generate a unique pipeline run identifier.
    run_id = uuid.uuid4().hex[:16]

    # Record the run start timestamp.
    started_at = utc_now()

    # Create the run-specific local output directory.
    run_dir = ROOT / "artifacts" / "stage16" / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    # Configure a stable consumer group with manual offset commits.
    consumer = Consumer(
        {
            "bootstrap.servers": settings.kafka_bootstrap_servers,
            "group.id": "global-banking-stage16-payment-pipeline",
            "client.id": f"stage16-payment-consumer-{run_id}",
            "auto.offset.reset": "earliest",
            "enable.auto.commit": False,
            "enable.partition.eof": False,
            "session.timeout.ms": 10000,
        }
    )

    # Create lists for offsets, accepted events and quarantined messages.
    processed_messages = []
    valid_events = []
    quarantine_objects = []

    # Create a map to detect duplicate and conflicting event identifiers.
    seen_event_ids = {}

    # Track the Bronze keys created by this run.
    bronze_objects = []

    # Track the number of duplicates skipped within this batch.
    duplicate_count = 0

    # Always close the consumer, including when a step fails.
    try:
        # Subscribe to the payment event topic.
        consumer.subscribe([settings.kafka_topic])

        # Poll the requested bounded source batch.
        messages = poll_messages(
            consumer,
            args.max_messages,
            args.idle_timeout_seconds,
        )

        # Fail clearly if no messages arrived before the timeout.
        if not messages:
            raise RuntimeError(
                "No payment event was received. Publish a fixture before running the consumer."
            )

        # Process each record and persist its raw or rejection object.
        for message in messages:
            # Read the original message bytes.
            raw_value = message.value() or b""

            # Record the message for a later post-persistence offset commit.
            processed_messages.append(message)

            # Attempt to decode and parse the JSON event.
            try:
                # Decode the message as UTF-8 JSON.
                event = json.loads(raw_value.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                # Persist malformed bytes to Quarantine before offset commit.
                key = quarantine_message(
                    s3_client,
                    settings,
                    message,
                    raw_value,
                    [f"Invalid JSON: {exc}"],
                    run_id,
                )

                # Track the quarantine object key.
                quarantine_objects.append(key)
                continue

            # Validate the event against the Stage 12 JSON Schema.
            errors = validation_errors(event, settings.schema_path)

            # Persist schema-invalid messages to Quarantine.
            if errors:
                # Write the rejection envelope before acknowledgement.
                key = quarantine_message(
                    s3_client,
                    settings,
                    message,
                    raw_value,
                    errors,
                    run_id,
                )

                # Track the quarantine object key.
                quarantine_objects.append(key)
                continue

            # Extract the event ID after schema validation succeeds.
            event_id = str(event["event_id"])

            # Calculate a canonical JSON representation for duplicate detection.
            canonical_event = json.dumps(
                event, sort_keys=True, separators=(",", ":")
            )

            # Calculate a fingerprint for stable lineage metadata.
            payload_hash = hashlib.sha256(canonical_event.encode("utf-8")).hexdigest()

            # Persist the original source bytes to the stable Bronze key.
            source_key = bronze_key(
                message.topic(), message.partition(), message.offset()
            )

            # Include source coordinates and hash as object metadata.
            put_bytes(
                s3_client,
                settings.s3_bucket,
                source_key,
                raw_value,
                content_type="application/json",
                metadata={
                    "pipeline-run-id": run_id,
                    "event-id-sha256": safe_event_hash(event_id),
                    "payload-sha256": payload_hash,
                },
            )

            # Record the Bronze object key for the run manifest.
            bronze_objects.append(source_key)

            # Detect an event ID repeated with an identical payload.
            if event_id in seen_event_ids and seen_event_ids[event_id] == payload_hash:
                # Count and skip an identical duplicate in the curated batch.
                duplicate_count += 1
                continue

            # Quarantine a conflicting payload that reuses an event ID.
            if event_id in seen_event_ids and seen_event_ids[event_id] != payload_hash:
                # Persist the conflict reason before acknowledging the Kafka message.
                key = quarantine_message(
                    s3_client,
                    settings,
                    message,
                    raw_value,
                    ["Conflicting payload reused an existing event_id."],
                    run_id,
                )

                # Track the quarantine object key.
                quarantine_objects.append(key)
                continue

            # Remember the event ID and fingerprint for this batch.
            seen_event_ids[event_id] = payload_hash

            # Copy the event before adding pipeline provenance fields.
            enriched_event = dict(event)

            # Record the pipeline run identifier.
            enriched_event["pipeline_run_id"] = run_id

            # Record when this pipeline ingested the event.
            enriched_event["ingested_at_utc"] = utc_now()

            # Record the source Kafka topic.
            enriched_event["source_topic"] = message.topic()

            # Record the source Kafka partition.
            enriched_event["source_partition"] = message.partition()

            # Record the source Kafka offset.
            enriched_event["source_offset"] = message.offset()

            # Record the canonical event payload fingerprint.
            enriched_event["payload_sha256"] = payload_hash

            # Add the enriched event to the DuckDB batch.
            valid_events.append(enriched_event)

        # Initialize transformation metadata for the run.
        transform_result = None

        # Build Silver and Gold only when at least one valid event exists.
        if valid_events:
            # Transform the event batch using DuckDB and write local Parquet files.
            transform_result = build_parquet_outputs(valid_events, run_dir, run_id)

            # Define the Silver object key for this pipeline run.
            silver_key = f"silver/payments/pipeline_run_id={run_id}/payment-events.parquet"

            # Define the Gold object key for this pipeline run.
            gold_key = (
                "gold/payment_currency_summary/"
                f"pipeline_run_id={run_id}/payment-currency-summary.parquet"
            )

            # Upload the Silver Parquet output to the S3-compatible bucket.
            put_file(
                s3_client,
                settings.s3_bucket,
                silver_key,
                Path(transform_result["silver_path"]),
                metadata={"pipeline-run-id": run_id, "data-layer": "silver"},
            )

            # Upload the Gold Parquet output to the S3-compatible bucket.
            put_file(
                s3_client,
                settings.s3_bucket,
                gold_key,
                Path(transform_result["gold_path"]),
                metadata={"pipeline-run-id": run_id, "data-layer": "gold"},
            )
        else:
            # Leave Silver and Gold outputs absent when every consumed record was rejected.
            silver_key = None
            gold_key = None

        # Build the run manifest after data outputs have been persisted.
        manifest = {
            "pipeline_run_id": run_id,
            "status": "outputs_persisted_before_offset_commit",
            "started_at_utc": started_at,
            "finished_at_utc": utc_now(),
            "source_topic": settings.kafka_topic,
            "consumer_group_id": "global-banking-stage16-payment-pipeline",
            "messages_consumed": len(processed_messages),
            "valid_events": len(valid_events),
            "quarantined_messages": len(quarantine_objects),
            "identical_duplicates_skipped": duplicate_count,
            "bronze_objects": bronze_objects,
            "quarantine_objects": quarantine_objects,
            "silver_object": silver_key,
            "gold_object": gold_key,
            "transform": transform_result,
            "offsets": [
                {
                    "topic": message.topic(),
                    "partition": message.partition(),
                    "offset": message.offset(),
                }
                for message in processed_messages
            ],
        }

        # Define the manifest key under the control prefix.
        manifest_key = f"control/manifests/pipeline_run_id={run_id}.json"

        # Persist the manifest before acknowledging source offsets.
        put_json(
            s3_client,
            settings.s3_bucket,
            manifest_key,
            manifest,
            metadata={"pipeline-run-id": run_id, "record-status": "completed"},
        )

        # Commit consumed offsets only after all output objects and the manifest exist.
        consumer.commit(asynchronous=False)

        # Save the local report with output keys and file locations.
        local_report = {
            **manifest,
            "status": "completed",
            "manifest_object": manifest_key,
            "s3_bucket": settings.s3_bucket,
            "local_run_directory": str(run_dir),
        }

        # Write the local run report outside tracked source directories.
        report_path = run_dir / "run-report.json"
        report_path.write_text(
            json.dumps(local_report, indent=2, sort_keys=True, default=str) + "\n",
            encoding="utf-8",
        )

        # Update a small pointer to the most recent local run report.
        latest_path = ROOT / "artifacts" / "stage16" / "latest-run.json"
        latest_path.write_text(
            json.dumps({"run_report": str(report_path)}, indent=2) + "\n",
            encoding="utf-8",
        )

        # Report the run ID and counts without printing payment content.
        print(
            "STAGE 16 PIPELINE PASS "
            f"run_id={run_id} "
            f"messages={len(processed_messages)} "
            f"valid={len(valid_events)} "
            f"quarantined={len(quarantine_objects)} "
            f"duplicates={duplicate_count}"
        )

        # Report Bronze object count.
        print(f"Bronze objects: {len(bronze_objects)}")

        # Report the Silver object key.
        print(f"Silver object: {silver_key}")

        # Report the Gold object key.
        print(f"Gold object: {gold_key}")

        # Report the S3 manifest key.
        print(f"Run manifest: {manifest_key}")

        # Report the local JSON run report path.
        print(f"Local run report: {report_path}")

        # Return a successful process status.
        return 0

    # Always close the consumer; auto-commit is disabled in its configuration.
    finally:
        consumer.close()


# Run the payment pipeline when invoked as a script.
if __name__ == "__main__":
    try:
        # Execute the bounded pipeline.
        raise SystemExit(main())
    except Exception as exc:
        # Print an actionable error without revealing credentials or full event payloads.
        print(f"ERROR: Stage 16 pipeline failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

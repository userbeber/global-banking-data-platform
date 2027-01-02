#!/usr/bin/env python3
"""Publish one explicitly approved synthetic event to the Stage 23 topic.

Default behavior is no publish. Choose exactly one of --dry-run or
--confirm-publish. The command refuses to create a topic and targets only the
isolated Stage 23 topic.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from confluent_kafka import Producer, TopicCollection  # noqa: E402
from confluent_kafka.admin import AdminClient, ConfigResource, ResourceType  # noqa: E402
from global_banking_readiness.event_time import kafka_timestamp_ms_to_utc  # noqa: E402
from global_banking_readiness.kafka_config import load_kafka_bootstrap_servers  # noqa: E402
from global_banking_readiness.kafka_interval import STAGE23_TOPIC  # noqa: E402
from global_banking_readiness.publisher import (  # noqa: E402
    build_synthetic_publish_record,
    validate_synthetic_publication_authorization,
)

DEFAULT_FIXTURE = ROOT / "data" / "contracts" / "examples" / "payment-event-v1-valid.json"
ALLOWED_FIXTURE_ROOTS = (ROOT / "data" / "contracts" / "examples", ROOT / "data" / "testing")


def validate_fixture_path(path: Path) -> Path:
    resolved = path.resolve()
    if not any(resolved.is_relative_to(allowed.resolve()) for allowed in ALLOWED_FIXTURE_ROOTS):
        raise ValueError("fixture must be inside data/contracts/examples or data/testing")
    if not resolved.is_file():
        raise FileNotFoundError("synthetic fixture file was not found")
    return resolved


def verify_topic(admin: AdminClient) -> None:
    # Use describe_topics, not list_topics: describing an unknown topic does not
    # invoke the metadata auto-create behavior documented for list_topics.
    future = admin.describe_topics(TopicCollection([STAGE23_TOPIC]))[STAGE23_TOPIC]
    try:
        description = future.result(timeout=10)
    except Exception as exc:
        raise RuntimeError(
            "Stage 23 topic does not exist or is inaccessible; publisher never creates topics"
        ) from exc
    if not description.partitions:
        raise RuntimeError("Stage 23 topic has no partitions")

    resource = ConfigResource(ResourceType.TOPIC, STAGE23_TOPIC)
    config = admin.describe_configs([resource])[resource].result(timeout=10)
    entry = config.get("message.timestamp.type")
    timestamp_type = str(getattr(entry, "value", entry)) if entry is not None else ""
    if timestamp_type != "CreateTime":
        raise RuntimeError("Stage 23 publisher requires message.timestamp.type=CreateTime")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--dry-run", action="store_true", help="validate and show metadata only; no network access")
    action.add_argument("--confirm-publish", action="store_true", help="explicitly publish one synthetic event")
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    args = parser.parse_args()

    try:
        fixture_path = validate_fixture_path(args.fixture)
        event = json.loads(fixture_path.read_text(encoding="utf-8"))
        record = build_synthetic_publish_record(
            event, ROOT / "schemas" / "json" / "payment-event-v1.schema.json"
        )
    except Exception as exc:
        print(f"ERROR: synthetic event preparation failed: {exc}", file=sys.stderr)
        return 2

    event_hash = hashlib.sha256(event["event_id"].encode("utf-8")).hexdigest()[:16]
    event_time = kafka_timestamp_ms_to_utc(record["timestamp"])
    if args.dry_run:
        print(json.dumps({
            "decision": "DRY_RUN_VALIDATED",
            "topic": STAGE23_TOPIC,
            "event_id_sha256_prefix": event_hash,
            "event_time_utc": event_time,
            "kafka_timestamp_ms": record["timestamp"],
            "timestamp_type_required": "CreateTime",
            "execution_authorized": False,
            "side_effects": {"kafka_records_published": 0, "kafka_offsets_modified": False},
        }, indent=2, sort_keys=True))
        return 0

    # Enforce local publication policy before making any Kafka connection.
    try:
        environment = json.loads(
            (ROOT / "config" / "data-readiness" / "environments" / "local.json")
            .read_text(encoding="utf-8")
        )
        kafka_config = json.loads(
            (ROOT / "config" / "data-readiness" / "stage23-kafka.json")
            .read_text(encoding="utf-8")
        )
        validate_synthetic_publication_authorization(environment, kafka_config)
    except Exception as exc:
        print(
            f"ERROR: synthetic publication is not authorized: {exc}",
            file=sys.stderr,
        )
        return 2

    try:
        bootstrap = load_kafka_bootstrap_servers(ROOT)
        admin = AdminClient({"bootstrap.servers": bootstrap})
        verify_topic(admin)
        producer = Producer({
            "bootstrap.servers": bootstrap,
            "client.id": "global-banking-stage23-synthetic-producer",
            "acks": "all",
            "enable.idempotence": True,
            "compression.type": "lz4",
            "linger.ms": 10,
        })
        delivery_results = []

        def on_delivery(error, message):
            delivery_results.append((error, message))

        producer.produce(**record, on_delivery=on_delivery)
        remaining = producer.flush(15)
        if remaining:
            raise RuntimeError(f"producer did not flush {remaining} message(s)")
        if len(delivery_results) != 1:
            raise RuntimeError("expected exactly one Kafka delivery callback")
        error, message = delivery_results[0]
        if error is not None:
            raise RuntimeError(f"Kafka delivery failed: {error}")
        timestamp_kind, actual_timestamp_ms = message.timestamp()
        if actual_timestamp_ms != record["timestamp"]:
            raise RuntimeError("broker-acknowledged timestamp differs from requested event timestamp")
        print(
            "PASS: Stage 23 synthetic event published "
            f"topic={message.topic()} partition={message.partition()} "
            f"offset={message.offset()} timestamp_type={timestamp_kind} "
            f"event_id_sha256_prefix={event_hash}"
        )
        return 0
    except Exception as exc:
        print(f"ERROR: Stage 23 synthetic publish failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Read-only Kafka timestamp-lookup planner for Stage 23.

This command reads topic metadata, timestamp type, watermarks, committed
positions and offsets_for_times candidates. It never subscribes, polls,
assigns, seeks, stores, commits, consumes, or publishes records.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from confluent_kafka import Consumer, OFFSET_INVALID, TopicCollection, TopicPartition  # noqa: E402
from confluent_kafka.admin import AdminClient, ConfigResource, ResourceType  # noqa: E402
from global_banking_readiness.event_time import to_kafka_timestamp_ms  # noqa: E402
from global_banking_readiness.kafka_config import load_kafka_bootstrap_servers  # noqa: E402
from global_banking_readiness.kafka_interval import (  # noqa: E402
    STAGE23_CONSUMER_GROUP,
    STAGE23_TOPIC,
    build_interval_candidate_plan,
)


def read_topic_timestamp_type(admin: AdminClient, topic: str) -> str:
    resource = ConfigResource(ResourceType.TOPIC, topic)
    future = admin.describe_configs([resource])[resource]
    config = future.result(timeout=10)
    entry = config.get("message.timestamp.type")
    if entry is None:
        raise RuntimeError("Kafka did not return message.timestamp.type for the topic")
    return str(getattr(entry, "value", entry))


def inspect_interval(start_utc: str, end_utc: str) -> dict:
    # Validate interval and millisecond precision before opening any connection.
    start_ms = to_kafka_timestamp_ms(start_utc, "start_utc")
    end_ms = to_kafka_timestamp_ms(end_utc, "end_utc")
    if end_ms <= start_ms:
        raise ValueError("end_utc must be later than start_utc")

    bootstrap = load_kafka_bootstrap_servers(ROOT)
    consumer = Consumer({
        "bootstrap.servers": bootstrap,
        "group.id": STAGE23_CONSUMER_GROUP,
        "client.id": "stage23-readonly-interval-planner",
        "enable.auto.commit": False,
        "enable.auto.offset.store": False,
        "auto.offset.reset": "earliest",
        "allow.auto.create.topics": False,
        "session.timeout.ms": 10000,
    })
    admin = AdminClient({"bootstrap.servers": bootstrap})

    try:
        # AdminClient.describe_topics is used instead of Consumer.list_topics:
        # list_topics can auto-create an unknown topic when broker auto-create is enabled.
        description_future = admin.describe_topics(
            TopicCollection([STAGE23_TOPIC])
        )[STAGE23_TOPIC]
        try:
            topic_description = description_future.result(timeout=10)
        except Exception as exc:
            raise RuntimeError(
                f"Stage 23 topic is absent or inaccessible: {STAGE23_TOPIC}. "
                "The planner does not create topics."
            ) from exc

        partition_ids = sorted(partition.id for partition in topic_description.partitions)
        if not partition_ids:
            raise RuntimeError("Stage 23 topic has no partitions")

        timestamp_type = read_topic_timestamp_type(admin, STAGE23_TOPIC)
        partition_requests = [TopicPartition(STAGE23_TOPIC, pid) for pid in partition_ids]
        committed_rows = consumer.committed(partition_requests, timeout=10)
        committed_by_partition = {
            row.partition: (None if row.offset == OFFSET_INVALID or row.offset < 0 else int(row.offset))
            for row in committed_rows
        }

        start_requests = [TopicPartition(STAGE23_TOPIC, pid, start_ms) for pid in partition_ids]
        end_requests = [TopicPartition(STAGE23_TOPIC, pid, end_ms) for pid in partition_ids]
        start_results = consumer.offsets_for_times(start_requests, timeout=10)
        end_results = consumer.offsets_for_times(end_requests, timeout=10)
        start_by_partition = {row.partition: row for row in start_results}
        end_by_partition = {row.partition: row for row in end_results}

        evidence = []
        for pid in partition_ids:
            low, high = consumer.get_watermark_offsets(
                TopicPartition(STAGE23_TOPIC, pid), timeout=10, cached=False
            )
            start_row = start_by_partition[pid]
            end_row = end_by_partition[pid]
            if start_row.error is not None:
                raise RuntimeError(f"Start timestamp lookup failed for partition {pid}: {start_row.error}")
            if end_row.error is not None:
                raise RuntimeError(f"End timestamp lookup failed for partition {pid}: {end_row.error}")

            start_offset = None if start_row.offset == OFFSET_INVALID or start_row.offset < 0 else int(start_row.offset)
            end_offset = None if end_row.offset == OFFSET_INVALID or end_row.offset < 0 else int(end_row.offset)
            evidence.append({
                "partition": int(pid),
                "low_watermark": int(low),
                "high_watermark": int(high),
                "start_lookup_offset": start_offset,
                "end_lookup_offset": end_offset,
                "committed_next_offset": committed_by_partition.get(pid),
            })

        return build_interval_candidate_plan(
            topic=STAGE23_TOPIC,
            consumer_group=STAGE23_CONSUMER_GROUP,
            start_utc=start_utc,
            end_utc=end_utc,
            timestamp_type=timestamp_type,
            partitions=evidence,
            expected_partition_ids=partition_ids,
        )
    finally:
        consumer.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-utc", required=True, help="Inclusive UTC start, e.g. 2027-01-01T00:00:00Z")
    parser.add_argument("--end-utc", required=True, help="Exclusive UTC end, e.g. 2027-01-01T01:00:00Z")
    args = parser.parse_args()
    try:
        result = inspect_interval(args.start_utc, args.end_utc)
    except Exception as exc:
        print(json.dumps({
            "decision": "BLOCKED",
            "execution_authorized": False,
            "error": str(exc),
            "side_effects": {
                "kafka_records_consumed": 0,
                "kafka_offsets_modified": False,
                "objects_published": 0,
                "pipeline_executed": False,
            },
        }, indent=2, sort_keys=True), file=sys.stderr)
        return 2

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["decision"] == "CANDIDATES_ONLY" else 2


if __name__ == "__main__":
    raise SystemExit(main())

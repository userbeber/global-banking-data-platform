#!/usr/bin/env python3
"""Read Kafka partition watermarks and group committed offsets without consuming."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from confluent_kafka import Consumer, OFFSET_INVALID, TopicPartition  # noqa: E402
from global_banking_orchestration.policy import calculate_pending_messages  # noqa: E402
from global_banking_pipeline.settings import load_settings  # noqa: E402

GROUP_ID = "global-banking-stage16-payment-pipeline"


def inspect_backlog() -> dict:
    settings = load_settings(ROOT)
    consumer = Consumer({
        "bootstrap.servers": settings.kafka_bootstrap_servers,
        "group.id": GROUP_ID,
        "client.id": "stage22-readiness-probe",
        "enable.auto.commit": False,
        "enable.auto.offset.store": False,
        "auto.offset.reset": "earliest",
        "session.timeout.ms": 10000,
    })
    try:
        metadata = consumer.list_topics(settings.kafka_topic, timeout=10)
        topic_metadata = metadata.topics.get(settings.kafka_topic)
        if topic_metadata is None or topic_metadata.error is not None:
            raise RuntimeError(f"Kafka topic metadata unavailable: {settings.kafka_topic}")
        partitions = sorted(topic_metadata.partitions)
        if not partitions:
            raise RuntimeError("Payment topic has no partitions")
        partition_results = []
        total_pending = 0
        topic_partitions = [TopicPartition(settings.kafka_topic, partition_id) for partition_id in partitions]
        committed = consumer.committed(topic_partitions, timeout=10)
        committed_by_partition = {item.partition: item.offset for item in committed}
        for partition_id in partitions:
            low, high = consumer.get_watermark_offsets(
                TopicPartition(settings.kafka_topic, partition_id),
                timeout=10,
                cached=False,
            )
            offset = committed_by_partition.get(partition_id, OFFSET_INVALID)
            pending = calculate_pending_messages(
                low, high, None if offset == OFFSET_INVALID else int(offset)
            )
            total_pending += pending
            partition_results.append({
                "partition": int(partition_id),
                "low_watermark": int(low),
                "high_watermark": int(high),
                "committed_next_offset": None if offset == OFFSET_INVALID else int(offset),
                "pending_messages": pending,
            })
        return {
            "topic": settings.kafka_topic,
            "consumer_group": GROUP_ID,
            "partition_count": len(partitions),
            "pending_messages": total_pending,
            "ready": total_pending > 0,
            "offsets_modified": False,
            "records_consumed": 0,
            "partitions": partition_results,
        }
    finally:
        consumer.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print machine-readable status")
    args = parser.parse_args()
    try:
        result = inspect_backlog()
    except Exception as exc:
        print(f"ERROR: Kafka backlog inspection failed: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, sort_keys=True))
    elif result["ready"]:
        print(f"PASS: {result['pending_messages']} uncommitted message(s) are ready on {result['topic']}")
    else:
        print(f"INFO: no uncommitted messages are currently available on {result['topic']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

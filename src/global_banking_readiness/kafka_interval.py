"""Pure planning of Kafka timestamp-lookup candidate offsets.

The result is intentionally advisory. Kafka timestamp lookup is not proof of
business-event-time completeness when CreateTime values can be out of order.
No function in this module connects to Kafka or changes offsets.
"""

from __future__ import annotations

from typing import Any

from .event_time import parse_event_time_utc, to_kafka_timestamp_ms

STAGE23_TOPIC = "global-banking.payment.events.stage23.v1"
STAGE23_CONSUMER_GROUP = "global-banking-stage23-payment-interval-pipeline"


def _offset(value: Any, field_name: str, *, allow_none: bool = False) -> int | None:
    if value is None and allow_none:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{field_name} must be a non-negative integer")
    return value


def build_interval_candidate_plan(
    *,
    topic: str,
    consumer_group: str,
    start_utc: str,
    end_utc: str,
    timestamp_type: str,
    partitions: list[dict[str, Any]],
    expected_partition_ids: list[int],
) -> dict[str, Any]:
    """Build a non-authorizing candidate plan from read-only partition evidence.

    Partition items require: partition, low_watermark, high_watermark,
    start_lookup_offset, end_lookup_offset, committed_next_offset.
    A lookup offset of None means Kafka found no record at/after the requested
    timestamp; the high watermark is reported as the candidate boundary.
    """
    start = parse_event_time_utc(start_utc, "start_utc")
    end = parse_event_time_utc(end_utc, "end_utc")
    if end <= start:
        raise ValueError("end_utc must be later than start_utc")

    start_ms = to_kafka_timestamp_ms(start_utc, "start_utc")
    end_ms = to_kafka_timestamp_ms(end_utc, "end_utc")
    if end_ms <= start_ms:
        raise ValueError("interval must span at least one Kafka timestamp millisecond")

    if topic != STAGE23_TOPIC:
        raise ValueError(f"planner is restricted to the dedicated Stage 23 topic: {STAGE23_TOPIC}")
    if not isinstance(consumer_group, str) or not consumer_group.strip():
        raise ValueError("consumer_group must be a non-empty string")

    expected = [_offset(item, "expected_partition_ids[]") for item in expected_partition_ids]
    if not expected:
        raise ValueError("expected_partition_ids must not be empty")
    if len(expected) != len(set(expected)):
        raise ValueError("expected_partition_ids must not contain duplicates")

    reasons: list[dict[str, str]] = []
    warnings = [
        "TIMESTAMP_LOOKUPS_ARE_CANDIDATES_ONLY",
        "OUT_OF_ORDER_EVENT_TIME_REQUIRES_RECORD_LEVEL_OCCURRED_AT_FILTERING",
        "SOURCE_WATERMARK_IS_NOT_PROVEN_BY_KAFKA_OFFSETS",
        "EXECUTION_DISABLED_BY_STAGE23_2_1",
    ]

    if timestamp_type != "CreateTime":
        reasons.append({
            "code": "TOPIC_TIMESTAMP_TYPE_NOT_CREATE_TIME",
            "message": "Stage 23 event-time planning requires topic message.timestamp.type=CreateTime.",
        })

    observed_ids: list[int] = []
    planned_partitions: list[dict[str, Any]] = []
    for item in partitions:
        if not isinstance(item, dict):
            raise ValueError("each partition evidence item must be an object")

        partition_id = _offset(item.get("partition"), "partition")
        low = _offset(item.get("low_watermark"), "low_watermark")
        high = _offset(item.get("high_watermark"), "high_watermark")
        start_lookup = _offset(item.get("start_lookup_offset"), "start_lookup_offset", allow_none=True)
        end_lookup = _offset(item.get("end_lookup_offset"), "end_lookup_offset", allow_none=True)
        committed = _offset(item.get("committed_next_offset"), "committed_next_offset", allow_none=True)
        observed_ids.append(partition_id)

        if high < low:
            reasons.append({
                "code": "INVALID_KAFKA_WATERMARKS",
                "message": f"Partition {partition_id}: high watermark is below low watermark.",
            })

        start_candidate = high if start_lookup is None else start_lookup
        end_candidate = high if end_lookup is None else end_lookup

        for label, candidate in (("start", start_candidate), ("end", end_candidate)):
            if not low <= candidate <= high:
                reasons.append({
                    "code": "LOOKUP_OFFSET_OUTSIDE_RETENTION",
                    "message": f"Partition {partition_id}: {label} lookup offset is outside [{low}, {high}].",
                })

        if end_candidate < start_candidate:
            reasons.append({
                "code": "TIMESTAMP_LOOKUPS_NOT_MONOTONIC",
                "message": f"Partition {partition_id}: end lookup precedes start lookup; no interval candidate is safe.",
            })

        if committed is not None and not low <= committed <= high:
            reasons.append({
                "code": "COMMITTED_OFFSET_OUTSIDE_RETENTION",
                "message": f"Partition {partition_id}: committed next offset is outside retained range.",
            })

        planned_partitions.append({
            "partition": partition_id,
            "low_watermark": low,
            "high_watermark": high,
            "committed_next_offset": committed,
            "start_lookup_found": start_lookup is not None,
            "end_lookup_found": end_lookup is not None,
            "candidate_start_offset": start_candidate,
            "candidate_end_offset_exclusive": end_candidate,
            "candidate_offset_span": max(0, end_candidate - start_candidate),
            "candidate_range_semantics": "[candidate_start_offset, candidate_end_offset_exclusive)",
        })

    if len(observed_ids) != len(set(observed_ids)):
        reasons.append({
            "code": "DUPLICATE_PARTITION_METADATA",
            "message": "Kafka metadata contains duplicate partition identifiers.",
        })
    if set(observed_ids) != set(expected):
        reasons.append({
            "code": "PARTITION_COVERAGE_MISMATCH",
            "message": "Observed partition IDs do not exactly match the expected metadata partition set.",
        })

    planned_partitions.sort(key=lambda row: row["partition"])
    return {
        "decision": "BLOCKED" if reasons else "CANDIDATES_ONLY",
        "execution_authorized": False,
        "execution_enabled": False,
        "topic": topic,
        "consumer_group": consumer_group,
        "topic_timestamp_type": timestamp_type,
        "interval": {
            "start_utc": start.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
            "end_utc": end.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
            "semantics": "[start_utc, end_utc)",
            "start_epoch_ms": start_ms,
            "end_epoch_ms": end_ms,
        },
        "expected_partition_ids": sorted(expected),
        "observed_partition_ids": sorted(observed_ids),
        "partitions": planned_partitions,
        "reason_codes": reasons,
        "warnings": warnings,
        "selection_semantics": (
            "Kafka offsets_for_times lower-bound candidates only. Exact inclusion must be "
            "verified by parsing each record's occurred_at; out-of-order CreateTime values "
            "can make timestamp-index candidates incomplete."
        ),
        "source_watermark_established": False,
        "side_effects": {
            "kafka_records_consumed": 0,
            "kafka_offsets_modified": False,
            "objects_published": 0,
            "pipeline_executed": False,
        },
    }

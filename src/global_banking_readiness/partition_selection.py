"""Pure UTC event-date partition selection for Stage 23.3."""

from __future__ import annotations

from datetime import datetime, time, timedelta, timezone
from typing import Any

from .event_time import (
    kafka_timestamp_ms_to_utc,
    parse_event_time_utc,
    to_kafka_timestamp_ms,
)

_INTERVAL_SEMANTICS = "[start_utc, end_utc)"


def _validated_boundary(value: Any, field_name: str) -> tuple[datetime, int]:
    """Validate a UTC, non-negative, millisecond-precision boundary."""
    parsed = parse_event_time_utc(value, field_name)
    epoch_ms = to_kafka_timestamp_ms(value, field_name)
    return parsed, epoch_ms


def build_event_date_partition_plan(
    *,
    start_utc: str,
    end_utc: str,
) -> dict[str, Any]:
    """Split a UTC half-open interval into contiguous UTC calendar-day segments.

    This function performs no I/O and does not authorize pipeline execution.
    """
    start, start_ms = _validated_boundary(start_utc, "start_utc")
    end, end_ms = _validated_boundary(end_utc, "end_utc")

    if end <= start or end_ms <= start_ms:
        raise ValueError("end_utc must be later than start_utc")

    canonical_start = kafka_timestamp_ms_to_utc(start_ms)
    canonical_end = kafka_timestamp_ms_to_utc(end_ms)

    segments: list[dict[str, Any]] = []
    cursor = start

    while cursor < end:
        partition_date = cursor.date().isoformat()
        day_start = datetime.combine(
            cursor.date(), time.min, tzinfo=timezone.utc
        )

        try:
            next_date = cursor.date() + timedelta(days=1)
            day_end = datetime.combine(
                next_date, time.min, tzinfo=timezone.utc
            )
        except OverflowError:
            day_end = end

        segment_start = max(cursor, day_start)
        segment_end = min(end, day_end)

        if segment_end <= segment_start:
            raise RuntimeError(
                "partition selection failed to advance the interval cursor"
            )

        segment_start_ms = to_kafka_timestamp_ms(
            segment_start.isoformat(), "partition_start_utc"
        )
        segment_end_ms = to_kafka_timestamp_ms(
            segment_end.isoformat(), "partition_end_utc"
        )

        segments.append({
            "partition_key": f"event_date={partition_date}",
            "partition_date": partition_date,
            "start_utc": kafka_timestamp_ms_to_utc(segment_start_ms),
            "end_utc": kafka_timestamp_ms_to_utc(segment_end_ms),
            "start_epoch_ms": segment_start_ms,
            "end_epoch_ms": segment_end_ms,
            "duration_ms": segment_end_ms - segment_start_ms,
            "semantics": _INTERVAL_SEMANTICS,
        })

        cursor = segment_end

    return {
        "decision": "PARTITIONS_SELECTED",
        "execution_authorized": False,
        "execution_enabled": False,
        "interval": {
            "start_utc": canonical_start,
            "end_utc": canonical_end,
            "semantics": _INTERVAL_SEMANTICS,
            "start_epoch_ms": start_ms,
            "end_epoch_ms": end_ms,
            "duration_ms": end_ms - start_ms,
        },
        "partitioning": {
            "strategy": "UTC_CALENDAR_DAY",
            "key_template": "event_date={partition_date}",
            "event_time_field": "occurred_at",
            "timezone": "UTC",
            "business_date_approved": False,
        },
        "partition_count": len(segments),
        "partitions": segments,
        "selection_semantics": (
            "Each partition represents the intersection of the requested "
            "half-open UTC interval and one UTC calendar day. Segments are "
            "ordered, contiguous, non-overlapping, and cover the complete "
            "requested interval."
        ),
        "source_watermark_established": False,
        "warnings": [
            "UTC_EVENT_DATE_IS_NOT_AN_APPROVED_BANKING_BUSINESS_DATE",
            "PARTITION_SELECTION_IS_PLANNING_ONLY",
        ],
        "side_effects": {
            "kafka_records_consumed": 0,
            "kafka_offsets_modified": False,
            "objects_published": 0,
            "pipeline_executed": False,
        },
    }

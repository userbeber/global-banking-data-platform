"""Strict UTC event-time conversion for Kafka CreateTime records.

Kafka record timestamps have millisecond precision. This module deliberately
rejects timestamps with finer precision rather than silently truncating them.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
_MILLISECONDS_PER_DAY = 86_400_000


def parse_event_time_utc(value: Any, field_name: str = "occurred_at") -> datetime:
    """Parse RFC 3339/ISO-8601 time and require an explicit zero UTC offset."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a non-empty ISO-8601 timestamp")

    normalized = value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"

    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ValueError(f"{field_name} must be a valid ISO-8601 timestamp") from exc

    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field_name} must include an explicit UTC offset")
    if parsed.utcoffset() != timedelta(0):
        raise ValueError(f"{field_name} must be expressed in UTC")
    return parsed.astimezone(timezone.utc)


def to_kafka_timestamp_ms(value: Any, field_name: str = "occurred_at") -> int:
    """Convert a UTC event timestamp into exact Unix epoch milliseconds."""
    parsed = parse_event_time_utc(value, field_name)
    if parsed < _EPOCH:
        raise ValueError(f"{field_name} must not be earlier than 1970-01-01T00:00:00Z")
    if parsed.microsecond % 1000:
        raise ValueError(
            f"{field_name} has sub-millisecond precision; Kafka timestamps use milliseconds"
        )

    delta = parsed - _EPOCH
    return (
        delta.days * _MILLISECONDS_PER_DAY
        + delta.seconds * 1000
        + delta.microseconds // 1000
    )


def kafka_timestamp_ms_to_utc(value: Any) -> str:
    """Convert non-negative Kafka epoch milliseconds into canonical UTC text."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("Kafka timestamp must be a non-negative integer in milliseconds")
    parsed = _EPOCH + timedelta(milliseconds=value)
    return parsed.isoformat(timespec="milliseconds").replace("+00:00", "Z")

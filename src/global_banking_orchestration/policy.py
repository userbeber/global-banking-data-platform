"""Pure policy functions shared by Stage 22 orchestration scripts and tests."""

from __future__ import annotations

from datetime import date
from typing import Any

AIRFLOW_VERSION = "3.4.1"
PYTHON_MINOR = "3.14"
MAX_BATCH_MESSAGES = 500
MAX_IDLE_TIMEOUT_SECONDS = 120
MAX_BACKFILL_WINDOW_DAYS = 31


def validate_batch_parameters(max_messages: int, idle_timeout_seconds: int) -> None:
    """Validate bounded run inputs before the pipeline is launched."""
    if isinstance(max_messages, bool) or not isinstance(max_messages, int):
        raise ValueError("max_messages must be an integer")
    if not 1 <= max_messages <= MAX_BATCH_MESSAGES:
        raise ValueError(f"max_messages must be between 1 and {MAX_BATCH_MESSAGES}")
    if isinstance(idle_timeout_seconds, bool) or not isinstance(idle_timeout_seconds, int):
        raise ValueError("idle_timeout_seconds must be an integer")
    if not 5 <= idle_timeout_seconds <= MAX_IDLE_TIMEOUT_SECONDS:
        raise ValueError(
            f"idle_timeout_seconds must be between 5 and {MAX_IDLE_TIMEOUT_SECONDS}"
        )


def calculate_pending_messages(
    low_watermark: int, high_watermark: int, committed_offset: int | None
) -> int:
    """Return uncommitted records without reading or changing Kafka offsets.

    `committed_offset` is the next offset to consume. None or a negative value
    means the group has no valid committed offset; Stage 16 uses earliest reset.
    """
    if low_watermark < 0 or high_watermark < 0:
        raise ValueError("Kafka watermarks cannot be negative")
    if high_watermark < low_watermark:
        raise ValueError("Kafka high watermark cannot be below low watermark")
    if committed_offset is not None and not isinstance(committed_offset, int):
        raise ValueError("committed_offset must be an integer or None")
    effective_offset = low_watermark
    if committed_offset is not None and committed_offset >= 0:
        effective_offset = max(low_watermark, committed_offset)
    return max(0, high_watermark - effective_offset)


def validate_backfill_window(
    start_date: str,
    end_date: str,
    *,
    today: date | None = None,
    max_days: int = MAX_BACKFILL_WINDOW_DAYS,
) -> dict[str, Any]:
    """Validate and describe a historical date window; never execute it."""
    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except (TypeError, ValueError) as exc:
        raise ValueError("Dates must use ISO YYYY-MM-DD format") from exc
    current = today or date.today()
    if end < start:
        raise ValueError("end_date must be on or after start_date")
    if end > current:
        raise ValueError("backfill end_date cannot be in the future")
    days = (end - start).days + 1
    if max_days < 1 or days > max_days:
        raise ValueError(f"backfill window cannot exceed {max_days} calendar days")
    return {
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "calendar_days": days,
        "execution_enabled": False,
        "status": "planning_only",
        "reason": (
            "Stage 16 is not business-date partition-aware; execute only after "
            "Stage 23 implements partition selection and idempotent publication."
        ),
    }

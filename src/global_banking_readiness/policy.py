"""Pure, side-effect-free data-readiness evaluation for Stage 23.

This module evaluates supplied evidence only. It does not connect to Kafka,
consume records, commit offsets, publish objects, or authorize execution.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any


def parse_utc_timestamp(value: Any, field_name: str) -> datetime:
    """Parse an ISO-8601 timestamp and require an explicit UTC offset."""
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
        raise ValueError(f"{field_name} must include a UTC offset")
    if parsed.utcoffset() != timedelta(0):
        raise ValueError(f"{field_name} must be expressed in UTC")
    return parsed.astimezone(timezone.utc)


def validate_interval(interval: Any) -> tuple[datetime, datetime]:
    """Validate a half-open UTC interval [start, end)."""
    if not isinstance(interval, dict):
        raise ValueError("interval must be a JSON object")
    start = parse_utc_timestamp(interval.get("start_utc"), "interval.start_utc")
    end = parse_utc_timestamp(interval.get("end_utc"), "interval.end_utc")
    if end <= start:
        raise ValueError("interval.end_utc must be later than interval.start_utc")
    return start, end


def _non_negative_int(value: Any, field_name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{field_name} must be a non-negative integer")
    return value


def evaluate_readiness(policy: dict[str, Any], evidence: dict[str, Any]) -> dict[str, Any]:
    """Evaluate source completeness, partition offsets and freshness evidence.

    Results are one of:
      * NOT_READY: evidence violates at least one readiness gate.
      * POLICY_INCOMPLETE: evidence is structurally sound but policy thresholds
        have not been approved/configured.
      * READY_FOR_REVIEW: evidence passes configured gates; this is not an
        execution authorization.

    `execution_authorized` is always False in this Stage 23 foundation package.
    """
    if not isinstance(policy, dict):
        raise ValueError("policy must be a JSON object")
    if not isinstance(evidence, dict):
        raise ValueError("evidence must be a JSON object")

    reasons: list[dict[str, str]] = []
    warnings: list[str] = []
    policy_status = policy.get("policy_status")
    if policy_status != "approved":
        warnings.append("READINESS_POLICY_NOT_APPROVED")

    interval_start, interval_end = validate_interval(evidence.get("interval"))
    evaluated_at = parse_utc_timestamp(evidence.get("evaluated_at_utc"), "evaluated_at_utc")
    source_watermark = parse_utc_timestamp(
        evidence.get("source_watermark_utc"), "source_watermark_utc"
    )

    completeness = policy.get("completeness", {})
    if not isinstance(completeness, dict):
        raise ValueError("policy.completeness must be a JSON object")
    allowed_lateness = completeness.get("allowed_lateness_seconds")
    if allowed_lateness is None:
        warnings.append("ALLOWED_LATENESS_THRESHOLD_NOT_CONFIGURED")
    else:
        allowed_lateness = _non_negative_int(
            allowed_lateness, "policy.completeness.allowed_lateness_seconds"
        )
        required_watermark = interval_end + timedelta(seconds=allowed_lateness)
        if source_watermark < required_watermark:
            reasons.append({
                "code": "SOURCE_WATERMARK_BEHIND_INTERVAL",
                "message": "Source watermark does not cover the requested interval plus allowed lateness.",
            })

    freshness = policy.get("freshness", {})
    if not isinstance(freshness, dict):
        raise ValueError("policy.freshness must be a JSON object")
    max_source_lag = freshness.get("max_source_lag_seconds")
    latest_event_value = evidence.get("latest_event_time_utc")
    if max_source_lag is None:
        warnings.append("MAX_SOURCE_LAG_THRESHOLD_NOT_CONFIGURED")
    else:
        max_source_lag = _non_negative_int(
            max_source_lag, "policy.freshness.max_source_lag_seconds"
        )
        if latest_event_value is None:
            reasons.append({
                "code": "LATEST_EVENT_TIME_MISSING",
                "message": "Freshness cannot be evaluated without latest_event_time_utc.",
            })
        else:
            latest_event = parse_utc_timestamp(latest_event_value, "latest_event_time_utc")
            age_seconds = (evaluated_at - latest_event).total_seconds()
            if age_seconds < 0:
                reasons.append({
                    "code": "LATEST_EVENT_TIME_IN_FUTURE",
                    "message": "Latest source event time is later than the evaluation time.",
                })
            elif age_seconds > max_source_lag:
                reasons.append({
                    "code": "SOURCE_DATA_STALE",
                    "message": "Latest source event exceeds the configured freshness threshold.",
                })

    partition_policy = policy.get("partition_contract", {})
    if not isinstance(partition_policy, dict):
        raise ValueError("policy.partition_contract must be a JSON object")
    require_offset_alignment = partition_policy.get("require_committed_offset_at_window_start", True)

    expected_ids = evidence.get("expected_partition_ids")
    if not isinstance(expected_ids, list) or not expected_ids:
        raise ValueError("expected_partition_ids must be a non-empty array")
    expected = [_non_negative_int(value, "expected_partition_ids[]") for value in expected_ids]
    if len(expected) != len(set(expected)):
        raise ValueError("expected_partition_ids must not contain duplicates")

    partitions = evidence.get("partitions")
    if not isinstance(partitions, list):
        raise ValueError("partitions must be an array")
    observed_ids: list[int] = []
    for item in partitions:
        if not isinstance(item, dict):
            raise ValueError("each partition evidence item must be a JSON object")
        partition_id = _non_negative_int(item.get("partition"), "partition.partition")
        observed_ids.append(partition_id)
        low = _non_negative_int(item.get("low_watermark"), "partition.low_watermark")
        high = _non_negative_int(item.get("high_watermark"), "partition.high_watermark")
        start_offset = _non_negative_int(item.get("interval_start_offset"), "partition.interval_start_offset")
        end_offset = _non_negative_int(item.get("interval_end_offset"), "partition.interval_end_offset")
        committed = item.get("committed_next_offset")
        if committed is not None:
            committed = _non_negative_int(committed, "partition.committed_next_offset")
        effective_committed = low if committed is None else committed

        if high < low:
            reasons.append({"code": "INVALID_KAFKA_WATERMARKS", "message": f"Partition {partition_id}: high watermark is below low watermark."})
        if not (low <= start_offset <= end_offset <= high):
            reasons.append({"code": "OFFSET_RANGE_OUTSIDE_RETENTION", "message": f"Partition {partition_id}: interval offsets are outside the retained Kafka range."})
        if require_offset_alignment and start_offset != effective_committed:
            reasons.append({"code": "CONSUMER_OFFSET_MISMATCH", "message": f"Partition {partition_id}: committed next offset does not equal the planned interval start."})

    if len(observed_ids) != len(set(observed_ids)):
        reasons.append({"code": "DUPLICATE_PARTITION_EVIDENCE", "message": "Partition evidence contains duplicate partition identifiers."})
    if set(observed_ids) != set(expected):
        reasons.append({"code": "PARTITION_COVERAGE_MISMATCH", "message": "Observed partitions do not exactly match the expected topic partition set."})

    if reasons:
        status = "NOT_READY"
    elif warnings or policy_status != "approved":
        status = "POLICY_INCOMPLETE"
    else:
        status = "READY_FOR_REVIEW"

    return {
        "decision": status,
        "execution_authorized": False,
        "execution_enabled_by_policy": policy.get("execution", {}).get("enabled") is True
        if isinstance(policy.get("execution", {}), dict) else False,
        "interval": {
            "start_utc": interval_start.isoformat().replace("+00:00", "Z"),
            "end_utc": interval_end.isoformat().replace("+00:00", "Z"),
            "semantics": "[start_utc, end_utc)",
        },
        "expected_partition_ids": sorted(expected),
        "observed_partition_ids": sorted(observed_ids),
        "reason_codes": reasons,
        "warnings": warnings,
        "side_effects": {
            "kafka_records_consumed": 0,
            "kafka_offsets_modified": False,
            "objects_published": 0,
            "pipeline_executed": False,
        },
    }

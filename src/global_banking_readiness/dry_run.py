"""Offline Stage 23.4 dry-run evidence composition.

This module accepts supplied JSON evidence only. It does not connect to
Kafka, PostgreSQL, object storage or Airflow, and never authorizes execution.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any

from .event_time import to_kafka_timestamp_ms
from .kafka_interval import (
    STAGE23_CONSUMER_GROUP,
    STAGE23_TOPIC,
    build_interval_candidate_plan,
)

STAGE23_SOURCE_SYSTEM = "payment-simulator"

from .partition_selection import build_event_date_partition_plan
from .policy import evaluate_readiness, parse_utc_timestamp


_SIDE_EFFECTS = {
    "kafka_records_consumed": 0,
    "kafka_offsets_modified": False,
    "objects_published": 0,
    "pipeline_executed": False,
}


def _object(value: Any, name: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be a JSON object")
    return value


def _strict_json_equal(actual: Any, expected: Any) -> bool:
    """Compare JSON values without Python bool/integer equivalence."""
    if type(actual) is not type(expected):
        return False

    if isinstance(actual, dict):
        return (
            actual.keys() == expected.keys()
            and all(
                _strict_json_equal(actual[key], expected[key])
                for key in actual
            )
        )

    if isinstance(actual, list):
        return (
            len(actual) == len(expected)
            and all(
                _strict_json_equal(left, right)
                for left, right in zip(actual, expected)
            )
        )

    return actual == expected


def _add_reason(
    reasons: list[dict[str, str]],
    code: str,
    message: str,
) -> None:
    if code not in {item["code"] for item in reasons}:
        reasons.append({"code": code, "message": message})


def _check_equal(
    reasons: list[dict[str, str]],
    actual: Any,
    expected: Any,
    code: str,
    description: str,
) -> None:
    if isinstance(expected, bool):
        mismatch = type(actual) is not bool or actual is not expected
    else:
        mismatch = actual != expected

    if mismatch:
        _add_reason(
            reasons,
            code,
            f"{description} does not match the Stage 23 dry-run configuration.",
        )


def _check_false(
    reasons: list[dict[str, str]],
    value: Any,
    description: str,
) -> None:
    if value is not False:
        _add_reason(
            reasons,
            "SAFETY_INVARIANT_VIOLATION",
            f"{description} must remain false.",
        )


def _check_side_effects(
    reasons: list[dict[str, str]],
    value: Any,
    description: str,
) -> None:
    valid = isinstance(value, dict) and set(value) == set(_SIDE_EFFECTS)

    if valid:
        for key, expected in _SIDE_EFFECTS.items():
            actual = value[key]
            if isinstance(expected, bool):
                if type(actual) is not bool or actual is not expected:
                    valid = False
                    break
            elif type(actual) is not int or actual != expected:
                valid = False
                break

    if not valid:
        _add_reason(
            reasons,
            "UNEXPECTED_SIDE_EFFECT_DECLARATION",
            f"{description} does not declare the required zero-side-effect state with exact JSON types.",
        )


def _interval_signature(document: dict[str, Any], name: str) -> tuple[int, int]:
    interval = _object(document.get("interval"), f"{name}.interval")
    start = to_kafka_timestamp_ms(interval.get("start_utc"), f"{name}.start_utc")
    end = to_kafka_timestamp_ms(interval.get("end_utc"), f"{name}.end_utc")
    if end <= start:
        raise ValueError(f"{name} interval end must be later than its start")
    return start, end


def _canonical_utc(epoch_ms: int) -> str:
    from .event_time import kafka_timestamp_ms_to_utc

    return kafka_timestamp_ms_to_utc(epoch_ms)


def _sha256_json(value: dict[str, Any]) -> str:
    canonical = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def _rebuild_candidate_plan(plan: dict[str, Any]) -> dict[str, Any]:
    """Recreate the candidate plan from its reported evidence.

    This verifies that derived candidate offsets and their descriptive fields
    agree with the existing pure Kafka planner. It performs no Kafka I/O.
    """
    partitions = plan.get("partitions")
    if not isinstance(partitions, list):
        raise ValueError("kafka_candidate_plan.partitions must be an array")

    source_rows: list[dict[str, Any]] = []
    for index, row_value in enumerate(partitions):
        row = _object(row_value, f"kafka_candidate_plan.partitions[{index}]")
        start_found = row.get("start_lookup_found")
        end_found = row.get("end_lookup_found")
        if not isinstance(start_found, bool) or not isinstance(end_found, bool):
            raise ValueError("candidate lookup-found fields must be booleans")

        source_rows.append({
            "partition": row.get("partition"),
            "low_watermark": row.get("low_watermark"),
            "high_watermark": row.get("high_watermark"),
            "start_lookup_offset": (
                row.get("candidate_start_offset") if start_found else None
            ),
            "end_lookup_offset": (
                row.get("candidate_end_offset_exclusive") if end_found else None
            ),
            "committed_next_offset": row.get("committed_next_offset"),
        })

    interval = _object(plan.get("interval"), "kafka_candidate_plan.interval")
    return build_interval_candidate_plan(
        topic=plan.get("topic"),
        consumer_group=plan.get("consumer_group"),
        start_utc=interval.get("start_utc"),
        end_utc=interval.get("end_utc"),
        timestamp_type=plan.get("topic_timestamp_type"),
        partitions=source_rows,
        expected_partition_ids=plan.get("expected_partition_ids"),
    )


def _compare_readiness_and_candidate_offsets(
    readiness_evidence: dict[str, Any],
    candidate_plan: dict[str, Any],
    reasons: list[dict[str, str]],
) -> None:
    readiness_rows = readiness_evidence.get("partitions")
    candidate_rows = candidate_plan.get("partitions")
    if not isinstance(readiness_rows, list) or not isinstance(candidate_rows, list):
        return

    readiness_ids = [
        row.get("partition") for row in readiness_rows if isinstance(row, dict)
    ]
    candidate_ids = [
        row.get("partition") for row in candidate_rows if isinstance(row, dict)
    ]
    if (
        len(readiness_ids) != len(set(readiness_ids))
        or len(candidate_ids) != len(set(candidate_ids))
        or set(readiness_ids) != set(candidate_ids)
    ):
        _add_reason(
            reasons,
            "READINESS_KAFKA_PARTITION_MISMATCH",
            "Readiness evidence and Kafka candidate plan do not describe the same partition set.",
        )
        return

    readiness_by_id = {
        row["partition"]: row for row in readiness_rows
    }
    candidate_by_id = {
        row["partition"]: row for row in candidate_rows
    }

    for partition_id in sorted(readiness_by_id):
        ready = readiness_by_id[partition_id]
        candidate = candidate_by_id[partition_id]

        pairs = (
            ("low_watermark", "low_watermark"),
            ("high_watermark", "high_watermark"),
            ("committed_next_offset", "committed_next_offset"),
            ("interval_start_offset", "candidate_start_offset"),
            ("interval_end_offset", "candidate_end_offset_exclusive"),
        )
        for readiness_field, candidate_field in pairs:
            if ready.get(readiness_field) != candidate.get(candidate_field):
                _add_reason(
                    reasons,
                    "READINESS_KAFKA_OFFSET_MISMATCH",
                    (
                        f"Partition {partition_id}: readiness field "
                        f"{readiness_field} does not match the corresponding "
                        f"Kafka candidate evidence."
                    ),
                )


def build_dry_run_record(
    *,
    policy: dict[str, Any],
    environment: dict[str, Any],
    kafka_config: dict[str, Any],
    readiness_evidence: dict[str, Any],
    kafka_candidate_plan: dict[str, Any],
    partition_plan: dict[str, Any],
    generated_at_utc: str,
) -> dict[str, Any]:
    """Compose a fail-closed Stage 23.4 dry-run record from supplied JSON.

    A returned READY_FOR_APPROVAL decision is only permission to submit
    evidence for human review. The approval remains pending and execution
    is always unauthorized.
    """
    policy = _object(policy, "policy")
    environment = _object(environment, "environment")
    kafka_config = _object(kafka_config, "kafka_config")
    readiness_evidence = _object(readiness_evidence, "readiness_evidence")
    kafka_candidate_plan = _object(kafka_candidate_plan, "kafka_candidate_plan")
    partition_plan = _object(partition_plan, "partition_plan")

    generated_at = parse_utc_timestamp(generated_at_utc, "generated_at_utc")
    generated_at_text = (
        generated_at.isoformat(timespec="milliseconds").replace("+00:00", "Z")
    )

    reasons: list[dict[str, str]] = []
    warnings: list[str] = []

    source = _object(policy.get("source"), "policy.source")
    execution_policy = _object(policy.get("execution"), "policy.execution")
    completeness_policy = _object(
        policy.get("completeness"), "policy.completeness"
    )
    freshness_policy = _object(policy.get("freshness"), "policy.freshness")
    partition_contract = _object(
        policy.get("partition_contract"), "policy.partition_contract"
    )

    # 1. Bind the readiness policy, Kafka config and all evidence to one source.
    topic = kafka_config.get("topic")
    consumer_group = kafka_config.get("consumer_group")

    _check_equal(
        reasons, topic, STAGE23_TOPIC,
        "STAGE23_TOPIC_NOT_ALLOWLISTED", "Kafka topic",
    )
    _check_equal(
        reasons, consumer_group, STAGE23_CONSUMER_GROUP,
        "STAGE23_CONSUMER_GROUP_NOT_ALLOWLISTED", "Kafka consumer group",
    )
    _check_equal(
        reasons, source.get("system"), STAGE23_SOURCE_SYSTEM,
        "STAGE23_SOURCE_SYSTEM_NOT_ALLOWLISTED", "Source system",
    )
    _check_equal(
        reasons, readiness_evidence.get("source_system"), STAGE23_SOURCE_SYSTEM,
        "READINESS_SOURCE_SYSTEM_NOT_ALLOWLISTED", "Readiness source system",
    )

    _check_equal(
        reasons, policy.get("environment"), kafka_config.get("environment"),
        "POLICY_ENVIRONMENT_MISMATCH", "Policy environment",
    )
    _check_equal(
        reasons, source.get("topic"), topic,
        "POLICY_TOPIC_MISMATCH", "Policy topic",
    )
    _check_equal(
        reasons, source.get("consumer_group"), consumer_group,
        "POLICY_CONSUMER_GROUP_MISMATCH", "Policy consumer group",
    )
    _check_equal(
        reasons, source.get("system"), readiness_evidence.get("source_system"),
        "READINESS_SOURCE_SYSTEM_MISMATCH", "Readiness source system",
    )
    _check_equal(
        reasons, readiness_evidence.get("topic"), topic,
        "READINESS_TOPIC_MISMATCH", "Readiness topic",
    )
    _check_equal(
        reasons, readiness_evidence.get("consumer_group"), consumer_group,
        "READINESS_CONSUMER_GROUP_MISMATCH", "Readiness consumer group",
    )
    _check_equal(
        reasons, kafka_candidate_plan.get("topic"), topic,
        "KAFKA_PLAN_TOPIC_MISMATCH", "Kafka candidate-plan topic",
    )
    _check_equal(
        reasons, kafka_candidate_plan.get("consumer_group"), consumer_group,
        "KAFKA_PLAN_CONSUMER_GROUP_MISMATCH", "Kafka candidate-plan consumer group",
    )
    _check_equal(
        reasons, source.get("event_time_field"), kafka_config.get("event_time_field"),
        "EVENT_TIME_FIELD_MISMATCH", "Event-time field",
    )
    _check_equal(
        reasons, source.get("event_time_timezone"), kafka_config.get("event_time_timezone"),
        "EVENT_TIME_TIMEZONE_MISMATCH", "Event-time timezone",
    )
    policy_interval = _object(policy.get("interval"), "policy.interval")
    _check_equal(
        reasons, policy_interval.get("semantics"),
        "[start_utc, end_utc)",
        "INTERVAL_SEMANTICS_MISMATCH", "Policy interval semantics",
    )

    # 2. Enforce local environment and policy safety invariants.
    _check_equal(
        reasons, environment.get("data_classification"), "synthetic_only",
        "NON_SYNTHETIC_ENVIRONMENT", "Environment data classification",
    )
    _check_equal(
        reasons, environment.get("readiness_evaluator"), "offline_evidence_only",
        "READINESS_EVALUATOR_NOT_OFFLINE", "Readiness evaluator mode",
    )
    _check_equal(
        reasons, environment.get("kafka_probe"), "read_only_metadata_and_offsets",
        "KAFKA_PROBE_NOT_READ_ONLY", "Kafka probe mode",
    )
    _check_false(reasons, environment.get("execution_enabled"), "Local execution")
    _check_false(reasons, environment.get("publication_enabled"), "Local publication")
    _check_equal(
        reasons, environment.get("airflow_dags_must_remain_paused"), True,
        "AIRFLOW_PAUSE_REQUIREMENT_MISSING", "Airflow DAG pause requirement",
    )
    _check_false(reasons, execution_policy.get("enabled"), "Policy execution")
    _check_equal(
        reasons,
        partition_contract.get("require_committed_offset_at_window_start"),
        True,
        "OFFSET_ALIGNMENT_REQUIREMENT_DISABLED",
        "Committed-offset alignment requirement",
    )
    _check_equal(
        reasons, execution_policy.get("requires_human_approval"), True,
        "HUMAN_APPROVAL_REQUIREMENT_MISSING", "Human approval requirement",
    )
    _check_equal(
        reasons, execution_policy.get("approval_reference_required"), True,
        "APPROVAL_REFERENCE_REQUIREMENT_MISSING", "Approval reference requirement",
    )

    _check_false(
        reasons, kafka_config.get("execution_enabled"), "Kafka-configured execution"
    )
    _check_equal(
        reasons, kafka_config.get("auto_create_topics"), False,
        "KAFKA_TOPIC_AUTO_CREATION_ENABLED", "Kafka topic auto-creation",
    )
    _check_equal(
        reasons, kafka_config.get("interval_planner_is_read_only"), True,
        "KAFKA_PLANNER_NOT_READ_ONLY", "Kafka interval planner read-only control",
    )
    _check_equal(
        reasons, kafka_config.get("timestamp_lookup_is_candidate_only"), True,
        "KAFKA_LOOKUP_NOT_CANDIDATE_ONLY", "Kafka timestamp lookup candidate-only control",
    )
    _check_equal(
        reasons, kafka_config.get("record_level_event_time_filter_required"), True,
        "RECORD_LEVEL_EVENT_TIME_FILTER_REQUIRED", "Record-level event-time filter requirement",
    )
    _check_equal(
        reasons, kafka_config.get("publisher_requires_explicit_confirmation"), True,
        "PUBLISHER_CONFIRMATION_REQUIREMENT_MISSING", "Synthetic publisher confirmation requirement",
    )
    _check_equal(
        reasons, kafka_config.get("source_watermark_established_by_offset_lookup"), False,
        "KAFKA_OFFSET_WATERMARK_CLAIM_INVALID", "Kafka offset watermark claim",
    )
    _check_equal(
        reasons, kafka_config.get("stage16_topic_and_group_may_be_modified"), False,
        "STAGE16_PROTECTION_MISSING", "Stage 16 protection",
    )
    _check_equal(
        reasons, kafka_config.get("timestamp_type_required"), "CreateTime",
        "KAFKA_TIMESTAMP_TYPE_REQUIREMENT_MISMATCH", "Kafka timestamp type requirement",
    )

    # 3. Confirm the readiness and candidate plans share the same UTC interval.
    signatures: dict[str, tuple[int, int]] = {}
    for name, document in (
        ("readiness_evidence", readiness_evidence),
        ("kafka_candidate_plan", kafka_candidate_plan),
        ("partition_plan", partition_plan),
    ):
        try:
            signatures[name] = _interval_signature(document, name)
        except (TypeError, ValueError, OverflowError) as exc:
            _add_reason(
                reasons,
                "INVALID_INTERVAL_EVIDENCE",
                f"{name} interval is invalid: {exc}",
            )

    if len(signatures) == 3:
        reference_signature = signatures["readiness_evidence"]
        for name, signature in signatures.items():
            if signature != reference_signature:
                _add_reason(
                    reasons,
                    "INTERVAL_EVIDENCE_MISMATCH",
                    f"{name} does not describe the same UTC interval as readiness evidence.",
                )

    # 4. Rebuild the Kafka candidate plan from the values it reports.
    rebuilt_candidate_plan: dict[str, Any] | None = None
    candidate_source_is_bound = (
        kafka_candidate_plan.get("topic") == topic
        and kafka_candidate_plan.get("consumer_group") == consumer_group
    )
    if candidate_source_is_bound:
        try:
            rebuilt_candidate_plan = _rebuild_candidate_plan(kafka_candidate_plan)
            if not _strict_json_equal(
                rebuilt_candidate_plan, kafka_candidate_plan
            ):
                _add_reason(
                    reasons,
                    "KAFKA_CANDIDATE_PLAN_TAMPER_OR_INCONSISTENCY",
                    "Reported Kafka candidate plan does not match a fresh offline reconstruction.",
                )
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            _add_reason(
                reasons,
                "KAFKA_CANDIDATE_PLAN_INVALID",
                f"Kafka candidate plan cannot be validated: {exc}",
            )

    _check_false(
        reasons,
        kafka_candidate_plan.get("execution_authorized"),
        "Kafka candidate-plan execution authorization",
    )
    _check_false(
        reasons,
        kafka_candidate_plan.get("execution_enabled"),
        "Kafka candidate-plan execution",
    )
    _check_false(
        reasons,
        kafka_candidate_plan.get("source_watermark_established"),
        "Kafka offset-derived source watermark",
    )
    _check_side_effects(
        reasons, kafka_candidate_plan.get("side_effects"), "Kafka candidate plan"
    )

    # 5. Rebuild the technical UTC partition plan from the requested interval.
    rebuilt_partition_plan: dict[str, Any] | None = None
    if "readiness_evidence" in signatures:
        interval = _object(readiness_evidence.get("interval"), "readiness_evidence.interval")
        try:
            rebuilt_partition_plan = build_event_date_partition_plan(
                start_utc=interval.get("start_utc"),
                end_utc=interval.get("end_utc"),
            )
            if not _strict_json_equal(rebuilt_partition_plan, partition_plan):
                _add_reason(
                    reasons,
                    "PARTITION_PLAN_TAMPER_OR_INCONSISTENCY",
                    "Reported UTC event-date partition plan does not match a fresh offline reconstruction.",
                )
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            _add_reason(
                reasons,
                "PARTITION_PLAN_INVALID",
                f"UTC event-date partition plan cannot be validated: {exc}",
            )

    _check_false(
        reasons, partition_plan.get("execution_authorized"),
        "Partition-plan execution authorization",
    )
    _check_false(
        reasons, partition_plan.get("execution_enabled"),
        "Partition-plan execution",
    )
    _check_false(
        reasons, partition_plan.get("source_watermark_established"),
        "Partition-plan source watermark",
    )
    _check_false(
        reasons,
        _object(partition_plan.get("partitioning", {}), "partition_plan.partitioning")
        .get("business_date_approved"),
        "Banking business-date approval",
    )
    _check_side_effects(
        reasons, partition_plan.get("side_effects"), "UTC partition plan"
    )

    # 6. Evaluate readiness only when the evidence belongs to this source.
    source_binding_codes = {
        "POLICY_ENVIRONMENT_MISMATCH",
        "POLICY_TOPIC_MISMATCH",
        "POLICY_CONSUMER_GROUP_MISMATCH",
        "READINESS_SOURCE_SYSTEM_MISMATCH",
        "READINESS_TOPIC_MISMATCH",
        "READINESS_CONSUMER_GROUP_MISMATCH",
        "STAGE23_TOPIC_NOT_ALLOWLISTED",
        "STAGE23_CONSUMER_GROUP_NOT_ALLOWLISTED",
        "STAGE23_SOURCE_SYSTEM_NOT_ALLOWLISTED",
        "READINESS_SOURCE_SYSTEM_NOT_ALLOWLISTED",
        "KAFKA_PLAN_TOPIC_MISMATCH",
        "KAFKA_PLAN_CONSUMER_GROUP_MISMATCH",
    }
    source_is_bound = not any(
        item["code"] in source_binding_codes for item in reasons
    )

    readiness_result: dict[str, Any]
    if source_is_bound:
        try:
            readiness_result = evaluate_readiness(policy, readiness_evidence)
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            readiness_result = {
                "decision": "INVALID_EVIDENCE",
                "reason_codes": [{
                    "code": "READINESS_EVIDENCE_INVALID",
                    "message": str(exc),
                }],
                "warnings": [],
            }
            _add_reason(
                reasons,
                "READINESS_EVIDENCE_INVALID",
                f"Readiness evidence cannot be evaluated: {exc}",
            )
    else:
        readiness_result = {
            "decision": "NOT_EVALUATED_SOURCE_MISMATCH",
            "reason_codes": [],
            "warnings": ["READINESS_EVIDENCE_NOT_EVALUATED_DUE_TO_SOURCE_MISMATCH"],
        }

    for item in readiness_result.get("reason_codes", []):
        if isinstance(item, dict) and "code" in item:
            _add_reason(
                reasons,
                item["code"],
                str(item.get("message", "Readiness evaluation failed.")),
            )

    if rebuilt_candidate_plan is not None:
        if rebuilt_candidate_plan["decision"] != "CANDIDATES_ONLY":
            _add_reason(
                reasons,
                "KAFKA_CANDIDATE_PLAN_BLOCKED",
                "Kafka interval planning is blocked; candidate offsets cannot be reviewed as a valid plan.",
            )
        _compare_readiness_and_candidate_offsets(
            readiness_evidence, kafka_candidate_plan, reasons
        )
    else:
        _add_reason(
            reasons,
            "KAFKA_CANDIDATE_PLAN_NOT_VERIFIED",
            "Kafka candidate plan could not be verified against the dedicated Stage 23 configuration.",
        )

    if readiness_result.get("decision") == "NOT_READY":
        _add_reason(
            reasons,
            "READINESS_NOT_READY",
            "Readiness evidence failed one or more configured readiness gates.",
        )
    elif readiness_result.get("decision") in {
        "INVALID_EVIDENCE",
        "NOT_EVALUATED_SOURCE_MISMATCH",
    }:
        _add_reason(
            reasons,
            "READINESS_NOT_EVALUATED",
            "Readiness evidence was not successfully evaluated for this source.",
        )

    # 7. Preserve policy and planner warnings without treating advisory
    # candidate-only warnings as execution approval.
    for warning in readiness_result.get("warnings", []):
        if isinstance(warning, str) and warning not in warnings:
            warnings.append(warning)
    for warning in kafka_candidate_plan.get("warnings", []):
        if isinstance(warning, str) and warning not in warnings:
            warnings.append(warning)
    for warning in partition_plan.get("warnings", []):
        if isinstance(warning, str) and warning not in warnings:
            warnings.append(warning)

    if policy.get("policy_status") != "approved":
        warnings.append("READINESS_POLICY_NOT_APPROVED")

    if completeness_policy.get("allowed_lateness_seconds") is None:
        warnings.append("ALLOWED_LATENESS_THRESHOLD_NOT_CONFIGURED")

    lateness_owner = completeness_policy.get("allowed_lateness_owner")
    if (
        not isinstance(lateness_owner, str)
        or not lateness_owner.strip()
        or lateness_owner.strip().casefold() == "to_be_assigned"
    ):
        warnings.append("ALLOWED_LATENESS_OWNER_NOT_ASSIGNED")

    if completeness_policy.get("allowed_lateness_approval") != "approved":
        warnings.append("ALLOWED_LATENESS_THRESHOLD_NOT_APPROVED")

    if freshness_policy.get("max_source_lag_seconds") is None:
        warnings.append("MAX_SOURCE_LAG_THRESHOLD_NOT_CONFIGURED")

    freshness_owner = freshness_policy.get("threshold_owner")
    if (
        not isinstance(freshness_owner, str)
        or not freshness_owner.strip()
        or freshness_owner.strip().casefold() == "to_be_assigned"
    ):
        warnings.append("FRESHNESS_THRESHOLD_OWNER_NOT_ASSIGNED")

    if freshness_policy.get("threshold_approval") != "approved":
        warnings.append("FRESHNESS_THRESHOLD_NOT_APPROVED")

    # Preserve warning order while removing duplicate messages.
    warnings = list(dict.fromkeys(warnings))

    policy_incomplete_warnings = {
        "READINESS_POLICY_NOT_APPROVED",
        "ALLOWED_LATENESS_THRESHOLD_NOT_CONFIGURED",
        "ALLOWED_LATENESS_OWNER_NOT_ASSIGNED",
        "ALLOWED_LATENESS_THRESHOLD_NOT_APPROVED",
        "MAX_SOURCE_LAG_THRESHOLD_NOT_CONFIGURED",
        "FRESHNESS_THRESHOLD_OWNER_NOT_ASSIGNED",
        "FRESHNESS_THRESHOLD_NOT_APPROVED",
    }

    if reasons:
        decision = "BLOCKED"
    elif (
        readiness_result.get("decision") != "READY_FOR_REVIEW"
        or policy_incomplete_warnings.intersection(warnings)
    ):
        decision = "POLICY_INCOMPLETE"
    else:
        decision = "READY_FOR_APPROVAL"

    # 8. Hash all input documents so an approval can be tied to exact evidence.
    input_documents = {
        "policy": policy,
        "environment": environment,
        "kafka_config": kafka_config,
        "readiness_evidence": readiness_evidence,
        "kafka_candidate_plan": kafka_candidate_plan,
        "partition_plan": partition_plan,
    }
    input_hashes = {
        name: _sha256_json(document)
        for name, document in input_documents.items()
    }
    fingerprint = _sha256_json(input_hashes)

    interval_start_ms, interval_end_ms = signatures.get(
        "readiness_evidence", (None, None)
    )

    source_watermark = readiness_evidence.get("source_watermark_utc")
    return {
        "record_type": "GLOBAL_BANKING_STAGE23_DRY_RUN",
        "record_version": 1,
        "generated_at_utc": generated_at_text,
        "decision": decision,
        "execution_authorized": False,
        "execution_enabled": False,
        "source_watermark_established_by_kafka_offsets": False,
        "plan_fingerprint_sha256": fingerprint,
        "policy": {
            "name": policy.get("policy_name"),
            "version": policy.get("policy_version"),
            "status": policy.get("policy_status"),
            "environment": policy.get("environment"),
        },
        "source": {
            "system": source.get("system"),
            "transport": source.get("transport"),
            "topic": topic,
            "consumer_group": consumer_group,
            "event_time_field": source.get("event_time_field"),
            "event_time_timezone": source.get("event_time_timezone"),
        },
        "interval": {
            "start_utc": (
                _canonical_utc(interval_start_ms)
                if interval_start_ms is not None else None
            ),
            "end_utc": (
                _canonical_utc(interval_end_ms)
                if interval_end_ms is not None else None
            ),
            "semantics": "[start_utc, end_utc)",
        },
        "source_watermark_evidence": {
            "timestamp_utc": source_watermark,
            "evidence_type": completeness_policy.get("evidence_type"),
            "provided_by": "readiness_evidence_input",
            "independently_verified_by_dry_run": False,
            "established_by_kafka_offset_lookup": False,
        },
        "readiness_evaluation": readiness_result,
        "kafka_candidate_plan": {
            "decision": kafka_candidate_plan.get("decision"),
            "topic_timestamp_type": kafka_candidate_plan.get("topic_timestamp_type"),
            "source_watermark_established": False,
            "selection_semantics": kafka_candidate_plan.get("selection_semantics"),
            "partitions": kafka_candidate_plan.get("partitions", []),
        },
        "event_date_partition_plan": {
            "decision": partition_plan.get("decision"),
            "partitioning": partition_plan.get("partitioning"),
            "partition_count": partition_plan.get("partition_count"),
            "partitions": partition_plan.get("partitions", []),
            "selection_semantics": partition_plan.get("selection_semantics"),
        },
        "reason_codes": reasons,
        "warnings": warnings,
        "approval": {
            "status": "PENDING",
            "required_for_execution": True,
            "approval_reference": None,
            "approver_id": None,
            "approved_at_utc": None,
            "requested_for_plan_sha256": fingerprint,
        },
        "input_sha256": input_hashes,
        "side_effects": dict(_SIDE_EFFECTS),
    }

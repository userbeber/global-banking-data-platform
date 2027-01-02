"""Pure preparation of approved synthetic Stage 23 Kafka records."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

from .event_time import to_kafka_timestamp_ms
from .kafka_interval import STAGE23_TOPIC

_ALLOWED_SOURCE_SYSTEM = "payment-simulator"
_ALLOWED_ID_PREFIXES = {
    "event_id": "evt-",
    "payment_id": "pay-",
    "customer_id": "cust-",
}


def validate_synthetic_publication_authorization(
    environment: dict[str, Any],
    kafka_config: dict[str, Any],
) -> None:
    """Fail closed unless local synthetic Stage 23 publication is enabled."""
    if not isinstance(environment, dict):
        raise ValueError("local environment configuration must be a JSON object")

    if not isinstance(kafka_config, dict):
        raise ValueError("Stage 23 Kafka configuration must be a JSON object")

    if environment.get("environment") != "local-wsl2":
        raise ValueError("publication is restricted to the local-wsl2 environment")

    if environment.get("data_classification") != "synthetic_only":
        raise ValueError("publication requires data_classification=synthetic_only")

    if environment.get("publication_enabled") is not True:
        raise ValueError(
            "publication blocked: local.json must explicitly set publication_enabled=true"
        )

    if environment.get("execution_enabled") is not False:
        raise ValueError("pipeline execution must remain disabled")

    if environment.get("airflow_dags_must_remain_paused") is not True:
        raise ValueError("Airflow DAGs must remain paused")

    if kafka_config.get("environment") != "local-synthetic-development":
        raise ValueError("publication is restricted to local synthetic development")

    if kafka_config.get("topic") != STAGE23_TOPIC:
        raise ValueError("publisher target must be the dedicated Stage 23 topic")

    if kafka_config.get("auto_create_topics") is not False:
        raise ValueError("Kafka topic auto-creation must remain disabled")

    if kafka_config.get("execution_enabled") is not False:
        raise ValueError("Stage 23 pipeline execution must remain disabled")

    if kafka_config.get("stage16_topic_and_group_may_be_modified") is not False:
        raise ValueError("Stage 16 topic and consumer group must remain protected")


def build_synthetic_publish_record(event: dict[str, Any], schema_path: Path) -> dict[str, Any]:
    """Validate and prepare a synthetic event with explicit Kafka CreateTime.

    This function performs no Kafka operation. It only returns the exact record
    arguments used by the separately guarded command-line publisher.
    """
    if not isinstance(event, dict):
        raise ValueError("synthetic event must be a JSON object")

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = list(validator.iter_errors(event))
    if errors:
        raise ValueError("payment event failed Stage 12 contract validation")

    if event.get("source_system") != _ALLOWED_SOURCE_SYSTEM:
        raise ValueError("Stage 23 publisher accepts source_system=payment-simulator only")

    for field, prefix in _ALLOWED_ID_PREFIXES.items():
        value = event.get(field)
        if not isinstance(value, str) or not value.startswith(prefix):
            raise ValueError(f"synthetic {field} must use the approved {prefix} prefix")

    timestamp_ms = to_kafka_timestamp_ms(event.get("occurred_at"), "occurred_at")
    value = json.dumps(event, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {
        "topic": STAGE23_TOPIC,
        "key": event["event_id"].encode("utf-8"),
        "value": value,
        "timestamp": timestamp_ms,
        "headers": [
            ("content-type", b"application/json"),
            ("contract-version", b"v1"),
            ("event-time-field", b"occurred_at"),
            ("event-time-semantics", b"UTC-epoch-milliseconds"),
        ],
    }

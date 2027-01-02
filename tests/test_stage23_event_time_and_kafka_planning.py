"""Offline tests for Stage 23.2.1 event-time and Kafka interval planning."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_readiness.event_time import (  # noqa: E402
    kafka_timestamp_ms_to_utc,
    parse_event_time_utc,
    to_kafka_timestamp_ms,
)
from global_banking_readiness.kafka_interval import (  # noqa: E402
    STAGE23_CONSUMER_GROUP,
    STAGE23_TOPIC,
    build_interval_candidate_plan,
)
from global_banking_readiness.publisher import (  # noqa: E402
    build_synthetic_publish_record,
    validate_synthetic_publication_authorization,
)


class EventTimeTests(unittest.TestCase):
    def test_utc_z_timestamp_converts_to_epoch_milliseconds(self):
        self.assertEqual(to_kafka_timestamp_ms("1970-01-01T00:00:01.234Z"), 1234)

    def test_zero_offset_iso_timestamp_is_accepted(self):
        parsed = parse_event_time_utc("2027-01-01T00:00:00+00:00")
        self.assertEqual(parsed.isoformat(), "2027-01-01T00:00:00+00:00")

    def test_timezone_naive_timestamp_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "explicit UTC offset"):
            to_kafka_timestamp_ms("2027-01-01T00:00:00")

    def test_non_utc_offset_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "expressed in UTC"):
            to_kafka_timestamp_ms("2027-01-01T01:00:00+01:00")

    def test_sub_millisecond_precision_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "sub-millisecond"):
            to_kafka_timestamp_ms("2027-01-01T00:00:00.123456Z")

    def test_pre_epoch_timestamp_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "earlier than 1970"):
            to_kafka_timestamp_ms("1969-12-31T23:59:59Z")

    def test_epoch_milliseconds_round_trip_to_canonical_utc(self):
        value = to_kafka_timestamp_ms("2027-01-01T00:00:00.123Z")
        self.assertEqual(kafka_timestamp_ms_to_utc(value), "2027-01-01T00:00:00.123Z")

    def test_boolean_is_not_an_epoch_timestamp(self):
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            kafka_timestamp_ms_to_utc(True)


class SyntheticPublisherPreparationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = ROOT / "schemas" / "json" / "payment-event-v1.schema.json"
        cls.fixture = json.loads(
            (ROOT / "data" / "contracts" / "examples" / "payment-event-v1-valid.json")
            .read_text(encoding="utf-8")
        )

    def test_record_uses_isolated_stage23_topic_and_occurred_at_timestamp(self):
        record = build_synthetic_publish_record(self.fixture, self.schema)
        self.assertEqual(record["topic"], STAGE23_TOPIC)
        self.assertEqual(record["timestamp"], to_kafka_timestamp_ms(self.fixture["occurred_at"]))
        self.assertEqual(record["key"], self.fixture["event_id"].encode())
        self.assertIn(("event-time-field", b"occurred_at"), record["headers"])

    def test_non_simulator_source_is_rejected(self):
        event = copy.deepcopy(self.fixture)
        event["source_system"] = "core-banking"
        with self.assertRaisesRegex(ValueError, "payment-simulator"):
            build_synthetic_publish_record(event, self.schema)

    def test_non_synthetic_customer_id_prefix_is_rejected(self):
        event = copy.deepcopy(self.fixture)
        event["customer_id"] = "customer-123"
        with self.assertRaisesRegex(ValueError, "cust-"):
            build_synthetic_publish_record(event, self.schema)

    def test_invalid_contract_event_is_rejected(self):
        event = copy.deepcopy(self.fixture)
        event["currency_code"] = "US"
        with self.assertRaisesRegex(ValueError, "contract validation"):
            build_synthetic_publish_record(event, self.schema)


class SyntheticPublisherAuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.environment = json.loads(
            (ROOT / "config" / "data-readiness" / "environments" / "local.json")
            .read_text(encoding="utf-8")
        )
        self.kafka_config = json.loads(
            (ROOT / "config" / "data-readiness" / "stage23-kafka.json")
            .read_text(encoding="utf-8")
        )

    def test_current_local_configuration_blocks_publication(self):
        with self.assertRaisesRegex(ValueError, "publication_enabled=true"):
            validate_synthetic_publication_authorization(
                self.environment, self.kafka_config
            )

    def test_explicit_synthetic_publication_enablement_passes_in_memory(self):
        environment = copy.deepcopy(self.environment)
        environment["publication_enabled"] = True

        validate_synthetic_publication_authorization(
            environment, self.kafka_config
        )

    def test_non_synthetic_classification_is_blocked(self):
        environment = copy.deepcopy(self.environment)
        environment["data_classification"] = "production"

        with self.assertRaisesRegex(ValueError, "synthetic_only"):
            validate_synthetic_publication_authorization(
                environment, self.kafka_config
            )

    def test_pipeline_execution_must_remain_disabled(self):
        environment = copy.deepcopy(self.environment)
        environment["publication_enabled"] = True
        environment["execution_enabled"] = True

        with self.assertRaisesRegex(ValueError, "execution must remain disabled"):
            validate_synthetic_publication_authorization(
                environment, self.kafka_config
            )

    def test_wrong_topic_is_blocked(self):
        kafka_config = copy.deepcopy(self.kafka_config)
        kafka_config["topic"] = "global-banking.payment.events.v1"

        environment = copy.deepcopy(self.environment)
        environment["publication_enabled"] = True

        with self.assertRaisesRegex(ValueError, "dedicated Stage 23 topic"):
            validate_synthetic_publication_authorization(
                environment, kafka_config
            )

    def test_topic_auto_creation_is_blocked(self):
        kafka_config = copy.deepcopy(self.kafka_config)
        kafka_config["auto_create_topics"] = True

        environment = copy.deepcopy(self.environment)
        environment["publication_enabled"] = True

        with self.assertRaisesRegex(ValueError, "auto-creation"):
            validate_synthetic_publication_authorization(
                environment, kafka_config
            )

    def test_stage16_modification_must_remain_prohibited(self):
        kafka_config = copy.deepcopy(self.kafka_config)
        kafka_config["stage16_topic_and_group_may_be_modified"] = True

        environment = copy.deepcopy(self.environment)
        environment["publication_enabled"] = True

        with self.assertRaisesRegex(ValueError, "Stage 16"):
            validate_synthetic_publication_authorization(
                environment, kafka_config
            )


class KafkaIntervalCandidateTests(unittest.TestCase):
    def setUp(self):
        self.kwargs = {
            "topic": STAGE23_TOPIC,
            "consumer_group": STAGE23_CONSUMER_GROUP,
            "start_utc": "2027-01-01T00:00:00Z",
            "end_utc": "2027-01-01T01:00:00Z",
            "timestamp_type": "CreateTime",
            "expected_partition_ids": [0],
            "partitions": [{
                "partition": 0,
                "low_watermark": 0,
                "high_watermark": 20,
                "start_lookup_offset": 5,
                "end_lookup_offset": 12,
                "committed_next_offset": None,
            }],
        }

    def test_valid_candidate_plan_is_not_authorized(self):
        result = build_interval_candidate_plan(**self.kwargs)
        self.assertEqual(result["decision"], "CANDIDATES_ONLY")
        self.assertFalse(result["execution_authorized"])
        self.assertEqual(result["partitions"][0]["candidate_start_offset"], 5)
        self.assertEqual(result["partitions"][0]["candidate_end_offset_exclusive"], 12)
        self.assertFalse(result["source_watermark_established"])

    def test_missing_timestamp_lookup_uses_high_watermark_as_candidate(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["partitions"][0]["start_lookup_offset"] = None
        kwargs["partitions"][0]["end_lookup_offset"] = None
        result = build_interval_candidate_plan(**kwargs)
        partition = result["partitions"][0]
        self.assertEqual(partition["candidate_start_offset"], 20)
        self.assertEqual(partition["candidate_end_offset_exclusive"], 20)
        self.assertFalse(partition["start_lookup_found"])

    def test_non_create_time_topic_is_blocked(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["timestamp_type"] = "LogAppendTime"
        result = build_interval_candidate_plan(**kwargs)
        self.assertEqual(result["decision"], "BLOCKED")
        self.assertIn("TOPIC_TIMESTAMP_TYPE_NOT_CREATE_TIME", {r["code"] for r in result["reason_codes"]})

    def test_topic_is_allowlisted(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["topic"] = "global-banking.payment.events.v1"
        with self.assertRaisesRegex(ValueError, "dedicated Stage 23 topic"):
            build_interval_candidate_plan(**kwargs)

    def test_end_lookup_before_start_lookup_is_blocked(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["partitions"][0]["start_lookup_offset"] = 12
        kwargs["partitions"][0]["end_lookup_offset"] = 7
        result = build_interval_candidate_plan(**kwargs)
        self.assertEqual(result["decision"], "BLOCKED")
        self.assertIn("TIMESTAMP_LOOKUPS_NOT_MONOTONIC", {r["code"] for r in result["reason_codes"]})

    def test_lookup_outside_retention_is_blocked(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["partitions"][0]["end_lookup_offset"] = 21
        result = build_interval_candidate_plan(**kwargs)
        self.assertEqual(result["decision"], "BLOCKED")
        self.assertIn("LOOKUP_OFFSET_OUTSIDE_RETENTION", {r["code"] for r in result["reason_codes"]})

    def test_partition_coverage_mismatch_is_blocked(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["expected_partition_ids"] = [0, 1]
        result = build_interval_candidate_plan(**kwargs)
        self.assertIn("PARTITION_COVERAGE_MISMATCH", {r["code"] for r in result["reason_codes"]})

    def test_duplicate_partition_evidence_is_blocked(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["partitions"].append(copy.deepcopy(kwargs["partitions"][0]))
        result = build_interval_candidate_plan(**kwargs)
        self.assertIn("DUPLICATE_PARTITION_METADATA", {r["code"] for r in result["reason_codes"]})

    def test_invalid_interval_is_rejected(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["end_utc"] = "2027-01-01T00:00:00Z"
        with self.assertRaisesRegex(ValueError, "later than"):
            build_interval_candidate_plan(**kwargs)

    def test_sub_millisecond_interval_boundary_is_rejected(self):
        kwargs = copy.deepcopy(self.kwargs)
        kwargs["start_utc"] = "2027-01-01T00:00:00.000001Z"
        with self.assertRaisesRegex(ValueError, "sub-millisecond"):
            build_interval_candidate_plan(**kwargs)


if __name__ == "__main__":
    unittest.main(verbosity=2)

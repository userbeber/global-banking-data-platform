"""Offline tests for Stage 23.4 dry-run evidence composition."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_readiness.dry_run import build_dry_run_record  # noqa: E402
from global_banking_readiness.event_time import (  # noqa: E402
    to_kafka_timestamp_ms,
)
from global_banking_readiness.kafka_interval import (  # noqa: E402
    STAGE23_CONSUMER_GROUP,
    STAGE23_TOPIC,
    build_interval_candidate_plan,
)
from global_banking_readiness.partition_selection import (  # noqa: E402
    build_event_date_partition_plan,
)


class Stage23DryRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def load(path):
            return json.loads(path.read_text(encoding="utf-8"))

        cls.policy_path = ROOT / (
            "config/data-readiness/readiness-policy-stage23-synthetic.json"
        )
        cls.environment_path = ROOT / "config/data-readiness/environments/local.json"
        cls.kafka_config_path = ROOT / "config/data-readiness/stage23-kafka.json"
        cls.schema_path = ROOT / "schemas/stage23-dry-run-record.schema.json"

        cls.checked_in_policy = load(cls.policy_path)
        cls.environment_template = load(cls.environment_path)
        cls.kafka_config_template = load(cls.kafka_config_path)
        cls.schema = load(cls.schema_path)

        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema,
            format_checker=Draft202012Validator.FORMAT_CHECKER,
        )

    def setUp(self):
        self.policy = copy.deepcopy(self.checked_in_policy)
        self.environment = copy.deepcopy(self.environment_template)
        self.kafka_config = copy.deepcopy(self.kafka_config_template)

        self.start_utc = "2027-01-01T00:00:00Z"
        self.end_utc = "2027-01-01T01:00:00Z"

        self.readiness_evidence = {
            "source_system": "payment-simulator",
            "topic": STAGE23_TOPIC,
            "consumer_group": STAGE23_CONSUMER_GROUP,
            "interval": {
                "start_utc": self.start_utc,
                "end_utc": self.end_utc,
            },
            "evaluated_at_utc": "2027-01-01T01:10:00Z",
            "source_watermark_utc": "2027-01-01T01:10:00Z",
            "latest_event_time_utc": "2027-01-01T01:05:00Z",
            "expected_partition_ids": [0],
            "partitions": [
                {
                    "partition": 0,
                    "low_watermark": 0,
                    "high_watermark": 25,
                    "committed_next_offset": None,
                    "interval_start_offset": 0,
                    "interval_end_offset": 18,
                }
            ],
            "evidence_note": (
                "Illustrative synthetic test evidence. "
                "Not collected from the live Kafka cluster."
            ),
        }

        self.kafka_candidate_plan = build_interval_candidate_plan(
            topic=STAGE23_TOPIC,
            consumer_group=STAGE23_CONSUMER_GROUP,
            start_utc=self.start_utc,
            end_utc=self.end_utc,
            timestamp_type="CreateTime",
            expected_partition_ids=[0],
            partitions=[
                {
                    "partition": 0,
                    "low_watermark": 0,
                    "high_watermark": 25,
                    "start_lookup_offset": 0,
                    "end_lookup_offset": 18,
                    "committed_next_offset": None,
                }
            ],
        )

        self.partition_plan = build_event_date_partition_plan(
            start_utc=self.start_utc,
            end_utc=self.end_utc,
        )

    def build(self, **overrides):
        arguments = {
            "policy": self.policy,
            "environment": self.environment,
            "kafka_config": self.kafka_config,
            "readiness_evidence": self.readiness_evidence,
            "kafka_candidate_plan": self.kafka_candidate_plan,
            "partition_plan": self.partition_plan,
            "generated_at_utc": "2027-01-01T01:15:00Z",
        }
        arguments.update(overrides)
        return build_dry_run_record(**arguments)

    def approved_policy(self):
        """Create an in-memory approved policy for positive-path testing."""
        policy = copy.deepcopy(self.policy)
        policy["policy_status"] = "approved"

        policy["completeness"]["allowed_lateness_seconds"] = 0
        policy["completeness"]["allowed_lateness_owner"] = "source-data-owner"
        policy["completeness"]["allowed_lateness_approval"] = "approved"

        policy["freshness"]["max_source_lag_seconds"] = 900
        policy["freshness"]["threshold_owner"] = "payment-product-owner"
        policy["freshness"]["threshold_approval"] = "approved"
        return policy

    def assert_valid_schema(self, record):
        self.validator.validate(record)

    def reason_codes(self, record):
        return {item["code"] for item in record["reason_codes"]}

    def test_draft_policy_produces_policy_incomplete_record(self):
        record = self.build()

        self.assertEqual(record["decision"], "POLICY_INCOMPLETE")
        self.assertEqual(
            record["readiness_evaluation"]["decision"],
            "POLICY_INCOMPLETE",
        )
        self.assertIn("READINESS_POLICY_NOT_APPROVED", record["warnings"])
        self.assertIn("ALLOWED_LATENESS_OWNER_NOT_ASSIGNED", record["warnings"])
        self.assertIn("FRESHNESS_THRESHOLD_OWNER_NOT_ASSIGNED", record["warnings"])
        self.assertEqual(len(record["warnings"]), len(set(record["warnings"])))
        self.assert_valid_schema(record)

    def test_record_always_has_pending_human_approval(self):
        record = self.build()

        self.assertEqual(record["approval"]["status"], "PENDING")
        self.assertTrue(record["approval"]["required_for_execution"])
        self.assertIsNone(record["approval"]["approval_reference"])
        self.assertIsNone(record["approval"]["approver_id"])
        self.assertIsNone(record["approval"]["approved_at_utc"])
        self.assertEqual(
            record["approval"]["requested_for_plan_sha256"],
            record["plan_fingerprint_sha256"],
        )

    def test_approved_in_memory_policy_can_reach_ready_for_approval(self):
        record = self.build(policy=self.approved_policy())

        self.assertEqual(record["decision"], "READY_FOR_APPROVAL")
        self.assertEqual(
            record["readiness_evaluation"]["decision"],
            "READY_FOR_REVIEW",
        )
        self.assertEqual(record["approval"]["status"], "PENDING")
        self.assertFalse(record["execution_authorized"])
        self.assertFalse(record["execution_enabled"])
        self.assert_valid_schema(record)

    def test_unapproved_threshold_cannot_reach_ready_for_approval(self):
        policy = self.approved_policy()
        policy["completeness"]["allowed_lateness_approval"] = "pending"

        record = self.build(policy=policy)

        self.assertEqual(record["decision"], "POLICY_INCOMPLETE")
        self.assertIn(
            "ALLOWED_LATENESS_THRESHOLD_NOT_APPROVED",
            record["warnings"],
        )

    def test_missing_threshold_owner_cannot_reach_ready_for_approval(self):
        policy = self.approved_policy()
        policy["freshness"]["threshold_owner"] = "to_be_assigned"

        record = self.build(policy=policy)

        self.assertEqual(record["decision"], "POLICY_INCOMPLETE")
        self.assertIn(
            "FRESHNESS_THRESHOLD_OWNER_NOT_ASSIGNED",
            record["warnings"],
        )

    def test_stage16_readiness_topic_is_rejected(self):
        evidence = copy.deepcopy(self.readiness_evidence)
        evidence["topic"] = "global-banking.payment.events.v1"
        evidence["consumer_group"] = "global-banking-stage16-payment-pipeline"

        record = self.build(readiness_evidence=evidence)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn("READINESS_TOPIC_MISMATCH", self.reason_codes(record))
        self.assertEqual(
            record["readiness_evaluation"]["decision"],
            "NOT_EVALUATED_SOURCE_MISMATCH",
        )

    def test_non_allowlisted_kafka_topic_is_rejected(self):
        config = copy.deepcopy(self.kafka_config)
        config["topic"] = "global-banking.payment.events.v1"

        record = self.build(kafka_config=config)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn("STAGE23_TOPIC_NOT_ALLOWLISTED", self.reason_codes(record))

    def test_non_allowlisted_consumer_group_is_rejected(self):
        config = copy.deepcopy(self.kafka_config)
        config["consumer_group"] = "global-banking-stage16-payment-pipeline"

        record = self.build(kafka_config=config)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "STAGE23_CONSUMER_GROUP_NOT_ALLOWLISTED",
            self.reason_codes(record),
        )

    def test_readiness_and_kafka_interval_must_match(self):
        evidence = copy.deepcopy(self.readiness_evidence)
        evidence["interval"]["end_utc"] = "2027-01-01T02:00:00Z"

        record = self.build(readiness_evidence=evidence)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn("INTERVAL_EVIDENCE_MISMATCH", self.reason_codes(record))

    def test_kafka_and_partition_interval_must_match(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["interval"]["end_utc"] = "2027-01-01T02:00:00Z"

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn("INTERVAL_EVIDENCE_MISMATCH", self.reason_codes(record))

    def test_kafka_candidate_offset_tampering_is_detected(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["partitions"][0]["candidate_end_offset_exclusive"] = 19

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertTrue(
            {
                "KAFKA_CANDIDATE_PLAN_TAMPER_OR_INCONSISTENCY",
                "READINESS_KAFKA_OFFSET_MISMATCH",
            }.intersection(self.reason_codes(record))
        )

    def test_partition_plan_tampering_is_detected(self):
        partitions = copy.deepcopy(self.partition_plan)
        partitions["partitions"][0]["partition_key"] = "event_date=2027-01-02"

        record = self.build(partition_plan=partitions)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "PARTITION_PLAN_TAMPER_OR_INCONSISTENCY",
            self.reason_codes(record),
        )

    def test_blocked_kafka_candidate_plan_is_not_accepted(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["decision"] = "BLOCKED"

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")

    def test_policy_cannot_disable_committed_offset_alignment(self):
        policy = copy.deepcopy(self.policy)
        policy["partition_contract"][
            "require_committed_offset_at_window_start"
        ] = False

        record = self.build(policy=policy)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "OFFSET_ALIGNMENT_REQUIREMENT_DISABLED",
            self.reason_codes(record),
        )

    def test_candidate_plan_boolean_cannot_replace_offset_span_integer(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["partitions"][0]["candidate_end_offset_exclusive"] = 1
        candidate["partitions"][0]["candidate_offset_span"] = True

        evidence = copy.deepcopy(self.readiness_evidence)
        evidence["partitions"][0]["interval_end_offset"] = 1

        record = self.build(
            kafka_candidate_plan=candidate,
            readiness_evidence=evidence,
        )

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "KAFKA_CANDIDATE_PLAN_TAMPER_OR_INCONSISTENCY",
            self.reason_codes(record),
        )

    def test_partition_plan_boolean_cannot_replace_partition_count_integer(self):
        partition_plan = copy.deepcopy(self.partition_plan)
        partition_plan["partition_count"] = True

        record = self.build(partition_plan=partition_plan)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "PARTITION_PLAN_TAMPER_OR_INCONSISTENCY",
            self.reason_codes(record),
        )

    def test_execution_enabled_environment_is_rejected(self):
        environment = copy.deepcopy(self.environment)
        environment["execution_enabled"] = True

        record = self.build(environment=environment)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "SAFETY_INVARIANT_VIOLATION",
            self.reason_codes(record),
        )
        self.assertFalse(record["execution_authorized"])

    def test_execution_authorized_candidate_input_is_rejected(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["execution_authorized"] = True

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertFalse(record["execution_authorized"])

    def test_unexpected_side_effect_declaration_is_rejected(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["side_effects"]["kafka_records_consumed"] = 1

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "UNEXPECTED_SIDE_EFFECT_DECLARATION",
            self.reason_codes(record),
        )

    def test_boolean_false_cannot_replace_zero_record_count(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["side_effects"]["kafka_records_consumed"] = False

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "UNEXPECTED_SIDE_EFFECT_DECLARATION",
            self.reason_codes(record),
        )

    def test_integer_zero_cannot_replace_boolean_offset_flag(self):
        candidate = copy.deepcopy(self.kafka_candidate_plan)
        candidate["side_effects"]["kafka_offsets_modified"] = 0

        record = self.build(kafka_candidate_plan=candidate)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "UNEXPECTED_SIDE_EFFECT_DECLARATION",
            self.reason_codes(record),
        )

    def test_integer_zero_cannot_replace_boolean_execution_flag(self):
        environment = copy.deepcopy(self.environment)
        environment["execution_enabled"] = 0

        record = self.build(environment=environment)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "SAFETY_INVARIANT_VIOLATION",
            self.reason_codes(record),
        )

    def test_integer_zero_cannot_replace_boolean_topic_auto_create_flag(self):
        config = copy.deepcopy(self.kafka_config)
        config["auto_create_topics"] = 0

        record = self.build(kafka_config=config)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn(
            "KAFKA_TOPIC_AUTO_CREATION_ENABLED",
            self.reason_codes(record),
        )

    def test_not_ready_source_watermark_blocks_dry_run(self):
        evidence = copy.deepcopy(self.readiness_evidence)
        evidence["source_watermark_utc"] = "2027-01-01T00:59:00Z"

        policy = self.approved_policy()
        record = self.build(policy=policy, readiness_evidence=evidence)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertIn("READINESS_NOT_READY", self.reason_codes(record))

    def test_kafka_offsets_are_not_claimed_as_source_watermark(self):
        record = self.build()

        self.assertFalse(record["source_watermark_established_by_kafka_offsets"])
        self.assertFalse(
            record["source_watermark_evidence"]["established_by_kafka_offset_lookup"]
        )
        self.assertFalse(
            record["source_watermark_evidence"]["independently_verified_by_dry_run"]
        )

    def test_utc_event_date_is_not_approved_business_date(self):
        record = self.build()

        self.assertFalse(
            record["event_date_partition_plan"]["partitioning"][
                "business_date_approved"
            ]
        )
        self.assert_valid_schema(record)

    def test_side_effects_are_always_zero(self):
        record = self.build()

        self.assertEqual(
            record["side_effects"],
            {
                "kafka_records_consumed": 0,
                "kafka_offsets_modified": False,
                "objects_published": 0,
                "pipeline_executed": False,
            },
        )
        self.assertFalse(record["execution_authorized"])
        self.assertFalse(record["execution_enabled"])

    def test_fingerprint_is_stable_for_the_same_inputs(self):
        first = self.build()
        second = self.build(generated_at_utc="2027-01-01T02:00:00Z")

        self.assertEqual(
            first["plan_fingerprint_sha256"],
            second["plan_fingerprint_sha256"],
        )
        self.assertNotEqual(first["generated_at_utc"], second["generated_at_utc"])

    def test_schema_rejects_boolean_candidate_offset_span(self):
        record = self.build()
        record["kafka_candidate_plan"]["partitions"][0][
            "candidate_offset_span"
        ] = True

        with self.assertRaises(ValidationError):
            self.validator.validate(record)

    def test_schema_rejects_boolean_partition_count(self):
        record = self.build()
        record["event_date_partition_plan"]["partition_count"] = True

        with self.assertRaises(ValidationError):
            self.validator.validate(record)

    def test_schema_rejects_unknown_readiness_evaluation_property(self):
        record = self.build()
        record["readiness_evaluation"]["unexpected_override"] = True

        with self.assertRaises(ValidationError):
            self.validator.validate(record)

    def test_schema_accepts_invalid_readiness_evidence_diagnostic(self):
        evidence = copy.deepcopy(self.readiness_evidence)
        evidence.pop("source_watermark_utc")

        record = self.build(readiness_evidence=evidence)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertEqual(
            record["readiness_evaluation"]["decision"],
            "INVALID_EVIDENCE",
        )
        self.assert_valid_schema(record)

    def test_schema_accepts_source_mismatch_diagnostic(self):
        evidence = copy.deepcopy(self.readiness_evidence)
        evidence["source_system"] = "unapproved-source"

        record = self.build(readiness_evidence=evidence)

        self.assertEqual(record["decision"], "BLOCKED")
        self.assertEqual(
            record["readiness_evaluation"]["decision"],
            "NOT_EVALUATED_SOURCE_MISMATCH",
        )
        self.assert_valid_schema(record)

    def test_schema_rejects_execution_authorization(self):
        record = self.build()
        record["execution_authorized"] = True

        with self.assertRaises(ValidationError):
            self.validator.validate(record)

    def test_schema_rejects_approved_status_without_approval_fields(self):
        record = self.build()
        record["approval"]["status"] = "APPROVED"

        with self.assertRaises(ValidationError):
            self.validator.validate(record)


if __name__ == "__main__":
    unittest.main(verbosity=2)

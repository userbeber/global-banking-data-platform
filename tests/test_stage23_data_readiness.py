"""Unit tests for the Stage 23 offline data-readiness evaluator."""

from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_readiness.policy import (  # noqa: E402
    evaluate_readiness,
    parse_utc_timestamp,
    validate_interval,
)


class Stage23ReadinessTests(unittest.TestCase):
    def setUp(self) -> None:
        self.policy = {
            "policy_status": "approved",
            "completeness": {"allowed_lateness_seconds": 0},
            "freshness": {"max_source_lag_seconds": 900},
            "partition_contract": {
                "require_committed_offset_at_window_start": True
            },
            "execution": {"enabled": False},
        }
        self.evidence = {
            "source_system": "payment-simulator",
            "topic": "global-banking.payment.events.v1",
            "consumer_group": "global-banking-stage16-payment-pipeline",
            "interval": {
                "start_utc": "2027-01-01T00:00:00Z",
                "end_utc": "2027-01-01T01:00:00Z",
            },
            "evaluated_at_utc": "2027-01-01T01:10:00Z",
            "source_watermark_utc": "2027-01-01T01:05:00Z",
            "latest_event_time_utc": "2027-01-01T00:58:00Z",
            "expected_partition_ids": [0],
            "partitions": [
                {
                    "partition": 0,
                    "low_watermark": 0,
                    "high_watermark": 25,
                    "committed_next_offset": 10,
                    "interval_start_offset": 10,
                    "interval_end_offset": 18,
                }
            ],
        }

    def test_valid_evidence_is_ready_for_review_but_not_authorized(self):
        result = evaluate_readiness(self.policy, self.evidence)
        self.assertEqual(result["decision"], "READY_FOR_REVIEW")
        self.assertFalse(result["execution_authorized"])
        self.assertFalse(result["side_effects"]["kafka_offsets_modified"])
        self.assertEqual(result["side_effects"]["kafka_records_consumed"], 0)

    def test_draft_policy_is_incomplete_even_when_evidence_passes(self):
        policy = copy.deepcopy(self.policy)
        policy["policy_status"] = "draft"
        result = evaluate_readiness(policy, self.evidence)
        self.assertEqual(result["decision"], "POLICY_INCOMPLETE")
        self.assertIn("READINESS_POLICY_NOT_APPROVED", result["warnings"])

    def test_unconfigured_lateness_blocks_ready_decision(self):
        policy = copy.deepcopy(self.policy)
        policy["completeness"]["allowed_lateness_seconds"] = None
        result = evaluate_readiness(policy, self.evidence)
        self.assertEqual(result["decision"], "POLICY_INCOMPLETE")
        self.assertIn("ALLOWED_LATENESS_THRESHOLD_NOT_CONFIGURED", result["warnings"])

    def test_unconfigured_freshness_blocks_ready_decision(self):
        policy = copy.deepcopy(self.policy)
        policy["freshness"]["max_source_lag_seconds"] = None
        result = evaluate_readiness(policy, self.evidence)
        self.assertEqual(result["decision"], "POLICY_INCOMPLETE")
        self.assertIn("MAX_SOURCE_LAG_THRESHOLD_NOT_CONFIGURED", result["warnings"])

    def test_source_watermark_behind_interval_is_not_ready(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["source_watermark_utc"] = "2027-01-01T00:59:59Z"
        result = evaluate_readiness(self.policy, evidence)
        self.assertEqual(result["decision"], "NOT_READY")
        self.assertEqual(result["reason_codes"][0]["code"], "SOURCE_WATERMARK_BEHIND_INTERVAL")

    def test_allowed_lateness_is_added_to_required_watermark(self):
        policy = copy.deepcopy(self.policy)
        policy["completeness"]["allowed_lateness_seconds"] = 600
        result = evaluate_readiness(policy, self.evidence)
        self.assertEqual(result["decision"], "NOT_READY")

    def test_stale_latest_event_is_not_ready(self):
        policy = copy.deepcopy(self.policy)
        policy["freshness"]["max_source_lag_seconds"] = 60
        result = evaluate_readiness(policy, self.evidence)
        self.assertEqual(result["decision"], "NOT_READY")
        self.assertIn("SOURCE_DATA_STALE", {item["code"] for item in result["reason_codes"]})

    def test_future_latest_event_is_not_ready(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["latest_event_time_utc"] = "2027-01-01T01:11:00Z"
        result = evaluate_readiness(self.policy, evidence)
        self.assertIn("LATEST_EVENT_TIME_IN_FUTURE", {item["code"] for item in result["reason_codes"]})

    def test_partition_set_must_match_topic_metadata(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["expected_partition_ids"] = [0, 1]
        result = evaluate_readiness(self.policy, evidence)
        self.assertIn("PARTITION_COVERAGE_MISMATCH", {item["code"] for item in result["reason_codes"]})

    def test_duplicate_partition_evidence_is_not_ready(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["partitions"].append(copy.deepcopy(evidence["partitions"][0]))
        result = evaluate_readiness(self.policy, evidence)
        self.assertIn("DUPLICATE_PARTITION_EVIDENCE", {item["code"] for item in result["reason_codes"]})

    def test_offset_range_outside_retention_is_not_ready(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["partitions"][0]["interval_start_offset"] = 26
        result = evaluate_readiness(self.policy, evidence)
        self.assertIn("OFFSET_RANGE_OUTSIDE_RETENTION", {item["code"] for item in result["reason_codes"]})

    def test_committed_offset_must_align_to_planned_window_start(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["partitions"][0]["committed_next_offset"] = 9
        result = evaluate_readiness(self.policy, evidence)
        self.assertIn("CONSUMER_OFFSET_MISMATCH", {item["code"] for item in result["reason_codes"]})

    def test_uninitialized_group_uses_low_watermark_as_effective_start(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["partitions"][0]["committed_next_offset"] = None
        evidence["partitions"][0]["interval_start_offset"] = 0
        result = evaluate_readiness(self.policy, evidence)
        self.assertEqual(result["decision"], "READY_FOR_REVIEW")

    def test_interval_must_be_half_open_and_increasing(self):
        with self.assertRaisesRegex(ValueError, "later than"):
            validate_interval({
                "start_utc": "2027-01-01T01:00:00Z",
                "end_utc": "2027-01-01T01:00:00Z",
            })

    def test_timestamps_require_explicit_utc(self):
        with self.assertRaisesRegex(ValueError, "include a UTC offset"):
            parse_utc_timestamp("2027-01-01T00:00:00", "test_timestamp")

    def test_non_utc_offset_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "expressed in UTC"):
            parse_utc_timestamp("2027-01-01T01:00:00+01:00", "test_timestamp")

    def test_boolean_is_not_accepted_as_offset(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["partitions"][0]["low_watermark"] = True
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            evaluate_readiness(self.policy, evidence)


if __name__ == "__main__":
    unittest.main(verbosity=2)

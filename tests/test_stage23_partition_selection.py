"""Offline tests for Stage 23.3 UTC event-date partition selection."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from jsonschema import Draft202012Validator, FormatChecker  # noqa: E402
from global_banking_readiness.partition_selection import (  # noqa: E402
    build_event_date_partition_plan,
)


class EventDatePartitionSelectionTests(unittest.TestCase):
    def plan(self, start: str, end: str) -> dict:
        return build_event_date_partition_plan(
            start_utc=start,
            end_utc=end,
        )

    def test_partial_single_day_interval(self):
        result = self.plan(
            "2027-01-01T10:15:00Z",
            "2027-01-01T11:45:00Z",
        )
        self.assertEqual(result["partition_count"], 1)
        row = result["partitions"][0]
        self.assertEqual(row["partition_key"], "event_date=2027-01-01")
        self.assertEqual(row["start_utc"], "2027-01-01T10:15:00.000Z")
        self.assertEqual(row["end_utc"], "2027-01-01T11:45:00.000Z")

    def test_interval_spanning_three_dates_is_clipped_at_midnight(self):
        result = self.plan(
            "2027-01-01T22:30:00Z",
            "2027-01-03T02:15:00Z",
        )
        self.assertEqual(
            [row["partition_key"] for row in result["partitions"]],
            [
                "event_date=2027-01-01",
                "event_date=2027-01-02",
                "event_date=2027-01-03",
            ],
        )
        self.assertEqual(
            [(row["start_utc"], row["end_utc"]) for row in result["partitions"]],
            [
                ("2027-01-01T22:30:00.000Z", "2027-01-02T00:00:00.000Z"),
                ("2027-01-02T00:00:00.000Z", "2027-01-03T00:00:00.000Z"),
                ("2027-01-03T00:00:00.000Z", "2027-01-03T02:15:00.000Z"),
            ],
        )

    def test_end_exactly_at_midnight_excludes_following_date(self):
        result = self.plan(
            "2027-01-01T20:00:00Z",
            "2027-01-02T00:00:00Z",
        )
        self.assertEqual(result["partition_count"], 1)
        self.assertEqual(
            result["partitions"][0]["partition_key"],
            "event_date=2027-01-01",
        )

    def test_full_utc_day_has_one_partition(self):
        result = self.plan(
            "2027-01-01T00:00:00Z",
            "2027-01-02T00:00:00Z",
        )
        self.assertEqual(result["partition_count"], 1)
        self.assertEqual(
            result["partitions"][0]["start_utc"],
            "2027-01-01T00:00:00.000Z",
        )
        self.assertEqual(
            result["partitions"][0]["end_utc"],
            "2027-01-02T00:00:00.000Z",
        )

    def test_start_at_midnight_includes_that_date(self):
        result = self.plan(
            "2027-01-02T00:00:00Z",
            "2027-01-02T00:00:01Z",
        )
        self.assertEqual(
            result["partitions"][0]["partition_key"],
            "event_date=2027-01-02",
        )

    def test_leap_day_is_selected(self):
        result = self.plan(
            "2028-02-28T23:00:00Z",
            "2028-03-01T01:00:00Z",
        )
        self.assertEqual(
            [row["partition_date"] for row in result["partitions"]],
            ["2028-02-28", "2028-02-29", "2028-03-01"],
        )

    def test_month_and_year_rollover(self):
        result = self.plan(
            "2026-12-31T23:30:00Z",
            "2027-01-01T00:30:00Z",
        )
        self.assertEqual(
            [row["partition_date"] for row in result["partitions"]],
            ["2026-12-31", "2027-01-01"],
        )

    def test_epoch_boundary_is_supported(self):
        result = self.plan(
            "1970-01-01T00:00:00Z",
            "1970-01-01T00:00:01Z",
        )
        self.assertEqual(result["interval"]["start_epoch_ms"], 0)
        self.assertEqual(result["partition_count"], 1)

    def test_naive_timestamp_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "explicit UTC offset"):
            self.plan("2027-01-01T00:00:00", "2027-01-01T01:00:00Z")

    def test_non_utc_offset_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "expressed in UTC"):
            self.plan(
                "2027-01-01T01:00:00+01:00",
                "2027-01-01T02:00:00+01:00",
            )

    def test_sub_millisecond_start_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "sub-millisecond"):
            self.plan(
                "2027-01-01T00:00:00.000001Z",
                "2027-01-01T01:00:00Z",
            )

    def test_sub_millisecond_end_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "sub-millisecond"):
            self.plan(
                "2027-01-01T00:00:00Z",
                "2027-01-01T01:00:00.000001Z",
            )

    def test_pre_epoch_timestamp_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "earlier than 1970"):
            self.plan(
                "1969-12-31T23:59:59Z",
                "1970-01-01T00:00:01Z",
            )

    def test_equal_boundaries_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "later than"):
            self.plan(
                "2027-01-01T00:00:00Z",
                "2027-01-01T00:00:00Z",
            )

    def test_reversed_interval_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "later than"):
            self.plan(
                "2027-01-01T02:00:00Z",
                "2027-01-01T01:00:00Z",
            )

    def test_invalid_timestamp_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "valid ISO-8601"):
            self.plan("not-a-timestamp", "2027-01-01T01:00:00Z")

    def test_segments_are_contiguous_and_cover_the_interval(self):
        result = self.plan(
            "2027-01-01T12:34:56.123Z",
            "2027-01-04T08:09:10.456Z",
        )
        rows = result["partitions"]
        self.assertEqual(rows[0]["start_utc"], result["interval"]["start_utc"])
        self.assertEqual(rows[-1]["end_utc"], result["interval"]["end_utc"])

        for previous, current in zip(rows, rows[1:]):
            self.assertEqual(previous["end_utc"], current["start_utc"])

        for row in rows:
            self.assertEqual(
                row["duration_ms"],
                row["end_epoch_ms"] - row["start_epoch_ms"],
            )

    def test_plan_is_deterministic(self):
        start = "2027-01-01T22:30:00Z"
        end = "2027-01-03T02:15:00Z"
        self.assertEqual(self.plan(start, end), self.plan(start, end))

    def test_plan_never_authorizes_execution_or_side_effects(self):
        result = self.plan(
            "2027-01-01T00:00:00Z",
            "2027-01-01T01:00:00Z",
        )
        self.assertEqual(result["decision"], "PARTITIONS_SELECTED")
        self.assertFalse(result["execution_authorized"])
        self.assertFalse(result["execution_enabled"])
        self.assertFalse(result["source_watermark_established"])
        self.assertEqual(
            result["side_effects"],
            {
                "kafka_records_consumed": 0,
                "kafka_offsets_modified": False,
                "objects_published": 0,
                "pipeline_executed": False,
            },
        )

    def test_utc_partition_is_not_marked_as_business_date(self):
        result = self.plan(
            "2027-01-01T00:00:00Z",
            "2027-01-01T01:00:00Z",
        )
        self.assertEqual(result["partitioning"]["timezone"], "UTC")
        self.assertFalse(result["partitioning"]["business_date_approved"])

    def test_result_conforms_to_json_schema(self):
        result = self.plan(
            "2027-01-01T22:30:00Z",
            "2027-01-03T02:15:00Z",
        )
        schema = json.loads(
            (ROOT / "schemas" / "event-date-partition-selection.schema.json")
            .read_text(encoding="utf-8")
        )
        validator = Draft202012Validator(
            schema,
            format_checker=FormatChecker(),
        )
        errors = list(validator.iter_errors(result))
        self.assertEqual(
            errors,
            [],
            msg="; ".join(error.message for error in errors),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)

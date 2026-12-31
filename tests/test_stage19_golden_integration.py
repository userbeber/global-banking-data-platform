# Golden-data contract, transformation and financial reconciliation regression tests.
import json
import duckdb
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from global_banking_pipeline.contract import validation_errors
from global_banking_pipeline.transform import build_parquet_outputs


class Stage19GoldenIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema_path = ROOT / "schemas/json/payment-event-v1.schema.json"
        cls.events = json.loads((ROOT / "data/testing/golden/payment-events.json").read_text(encoding="utf-8"))
        cls.expected = json.loads((ROOT / "data/testing/golden/payment-currency-summary.expected.json").read_text(encoding="utf-8"))

    def test_all_golden_events_satisfy_the_payment_contract(self):
        for event in self.events:
            with self.subTest(event_id=event["event_id"]):
                self.assertEqual(validation_errors(event, self.schema_path), [])

    def test_duckdb_silver_and_gold_match_exact_currency_expectations(self):
        with tempfile.TemporaryDirectory() as directory:
            result = build_parquet_outputs(self.events, Path(directory), "stage19-golden-run")
        self.assertEqual(result["silver_rows"], self.expected["expected_silver_rows"])
        self.assertEqual(result["silver_readback_rows"], self.expected["expected_silver_rows"])
        self.assertEqual(result["gold_rows"], self.expected["expected_gold_rows"])
        self.assertEqual(result["totals_by_currency"], self.expected["expected_totals_by_currency"])
        self.assertEqual(result["invalid_silver_rows"], 0)

    def test_gold_parquet_readback_matches_expected_aggregates(self):
        with tempfile.TemporaryDirectory() as directory:
            result = build_parquet_outputs(self.events, Path(directory), "stage19-parquet-readback")
            connection = duckdb.connect(database=":memory:")
            try:
                actual = connection.execute(
                    "SELECT currency_code, payment_event_count, "
                    "CAST(total_amount_minor_units AS VARCHAR) "
                    "FROM read_parquet(?) ORDER BY currency_code",
                    [result["gold_path"]],
                ).fetchall()
            finally:
                connection.close()
        expected = [
            (item["currency_code"], item["payment_event_count"], item["total_amount_minor_units"])
            for item in self.expected["expected_totals_by_currency"]
        ]
        self.assertEqual(actual, expected)

    def test_gold_result_is_independent_of_input_order(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            forward = build_parquet_outputs(self.events, Path(first), "forward-run")
            reverse = build_parquet_outputs(list(reversed(self.events)), Path(second), "reverse-run")
        self.assertEqual(forward["totals_by_currency"], reverse["totals_by_currency"])
        self.assertEqual(forward["silver_rows"], reverse["silver_rows"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Unit tests for the Stage 16 contract and DuckDB transformations."""

# Import standard-library modules for JSON, paths and temporary directories.
import json
import sys
import tempfile
import unittest
from pathlib import Path

# Add the repository source directory to Python's import path.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

# Import the Stage 16 contract and transformation functions.
from global_banking_pipeline.contract import validation_errors, validate_payment_event
from global_banking_pipeline.transform import build_parquet_outputs


# Define a test case for contract validation and DuckDB transformations.
class Stage16PipelineTests(unittest.TestCase):
    # Return the committed synthetic payment-event fixture.
    @classmethod
    def setUpClass(cls):
        # Locate the Stage 12 event fixture.
        cls.fixture_path = (
            ROOT / "data/contracts/examples/payment-event-v1-valid.json"
        )

        # Locate the authoritative Stage 12 v1 JSON Schema.
        cls.schema_path = ROOT / "schemas/json/payment-event-v1.schema.json"

        # Load the fixture once for the unit tests.
        with cls.fixture_path.open("r", encoding="utf-8") as source:
            cls.valid_event = json.load(source)

    # Confirm that the approved fixture passes the schema.
    def test_stage12_valid_fixture_passes(self):
        # Validate the event and expect no exception.
        validate_payment_event(self.valid_event, self.schema_path)

        # Assert no contract errors are returned.
        self.assertEqual(validation_errors(self.valid_event, self.schema_path), [])

    # Confirm that an invalid currency is rejected when the Stage 12 schema defines the pattern.
    def test_invalid_currency_is_rejected(self):
        # Copy the fixture so the shared test object remains unchanged.
        invalid_event = dict(self.valid_event)

        # Set a clearly invalid currency value.
        invalid_event["currency_code"] = "US"

        # Assert at least one JSON Schema error is returned.
        self.assertTrue(validation_errors(invalid_event, self.schema_path))

    # Confirm that missing event identifiers are rejected.
    def test_missing_event_id_is_rejected(self):
        # Copy the fixture.
        invalid_event = dict(self.valid_event)

        # Remove the required event identifier.
        invalid_event.pop("event_id", None)

        # Assert the Stage 12 contract rejects the event.
        self.assertTrue(validation_errors(invalid_event, self.schema_path))

    # Confirm DuckDB creates the Silver and Gold Parquet outputs.
    def test_duckdb_builds_silver_and_gold_parquet(self):
        # Create a temporary output directory.
        with tempfile.TemporaryDirectory() as temporary_directory:
            # Define the output location.
            output_dir = Path(temporary_directory)

            # Add pipeline metadata to the event.
            enriched_event = dict(self.valid_event)

            # Supply the pipeline run identifier.
            enriched_event["pipeline_run_id"] = "unittest-run"

            # Supply ingestion timestamp metadata.
            enriched_event["ingested_at_utc"] = "2026-12-30T00:00:00+00:00"

            # Supply Kafka source topic metadata.
            enriched_event["source_topic"] = "unittest-topic"

            # Supply Kafka source partition metadata.
            enriched_event["source_partition"] = 0

            # Supply Kafka source offset metadata.
            enriched_event["source_offset"] = 0

            # Supply a deterministic payload fingerprint.
            enriched_event["payload_sha256"] = "unit-test-fingerprint"

            # Run the DuckDB transformation.
            result = build_parquet_outputs(
                [enriched_event],
                output_dir,
                "unittest-run",
            )

            # Verify one valid Silver row was produced.
            self.assertEqual(result["silver_rows"], 1)

            # Verify Silver Parquet readback matches the expected row count.
            self.assertEqual(result["silver_readback_rows"], 1)

            # Verify the Gold summary has one currency row.
            self.assertEqual(result["gold_rows"], 1)

            # Verify both Parquet files exist.
            self.assertTrue(Path(result["silver_path"]).is_file())
            self.assertTrue(Path(result["gold_path"]).is_file())

            # Verify no Silver quality failures occurred.
            self.assertEqual(result["invalid_silver_rows"], 0)


# Run unit tests when the file is executed directly.
if __name__ == "__main__":
    # Execute the standard-library unit test runner.
    unittest.main()

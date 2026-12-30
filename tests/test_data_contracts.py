"""Unit tests for the Stage 12 local data-contract demonstration."""

# Import the unittest framework from Python's standard library.
import unittest
# Import paths for repository test fixtures.
from pathlib import Path
# Import the validator functions from the project script.
from scripts.validate_data_contracts import compatibility_issues, load_json, validate_instance

# Resolve the repository root relative to this test file.
ROOT = Path(__file__).resolve().parents[1]
# Define the schema and fixture directories.
SCHEMAS = ROOT / "schemas" / "json"
EXAMPLES = ROOT / "data" / "contracts" / "examples"

# Define automated tests for the payment-event contract.
class PaymentContractTests(unittest.TestCase):
    # Verify that the valid v1 event satisfies the v1 schema.
    def test_valid_v1_event(self):
        # Load the v1 schema.
        schema = load_json(SCHEMAS / "payment-event-v1.schema.json")
        # Load the valid v1 payload.
        payload = load_json(EXAMPLES / "payment-event-v1-valid.json")
        # Assert that no validation errors are returned.
        self.assertEqual(validate_instance(payload, schema), [])

    # Verify that the valid v2 event satisfies the v2 schema.
    def test_valid_v2_event(self):
        # Load the v2 schema.
        schema = load_json(SCHEMAS / "payment-event-v2.schema.json")
        # Load the valid v2 payload.
        payload = load_json(EXAMPLES / "payment-event-v2-valid.json")
        # Assert that no validation errors are returned.
        self.assertEqual(validate_instance(payload, schema), [])

    # Verify that negative amounts are rejected.
    def test_negative_amount_is_rejected(self):
        # Load the v1 schema.
        schema = load_json(SCHEMAS / "payment-event-v1.schema.json")
        # Load the invalid negative-amount event.
        payload = load_json(EXAMPLES / "payment-event-invalid-negative-amount.json")
        # Assert that validation reports at least one error.
        self.assertTrue(validate_instance(payload, schema))

    # Verify that malformed currency codes are rejected.
    def test_invalid_currency_is_rejected(self):
        # Load the v1 schema.
        schema = load_json(SCHEMAS / "payment-event-v1.schema.json")
        # Load the invalid-currency event.
        payload = load_json(EXAMPLES / "payment-event-invalid-currency.json")
        # Assert that validation reports at least one error.
        self.assertTrue(validate_instance(payload, schema))

    # Verify that missing event IDs are rejected.
    def test_missing_event_id_is_rejected(self):
        # Load the v1 schema.
        schema = load_json(SCHEMAS / "payment-event-v1.schema.json")
        # Load the event without event_id.
        payload = load_json(EXAMPLES / "payment-event-invalid-missing-event-id.json")
        # Assert that validation reports at least one error.
        self.assertTrue(validate_instance(payload, schema))

    # Verify that the additive v1-to-v2 change is compatible.
    def test_additive_v2_change_is_compatible(self):
        # Load the previous schema.
        old_schema = load_json(SCHEMAS / "payment-event-v1.schema.json")
        # Load the additive new schema.
        new_schema = load_json(SCHEMAS / "payment-event-v2.schema.json")
        # Assert that no compatibility issues are found.
        self.assertEqual(compatibility_issues(old_schema, new_schema), [])

    # Verify that a breaking schema change is detected.
    def test_breaking_change_is_detected(self):
        # Load the previous schema.
        old_schema = load_json(SCHEMAS / "payment-event-v1.schema.json")
        # Load the deliberately incompatible schema.
        new_schema = load_json(SCHEMAS / "payment-event-v2-breaking-example.schema.json")
        # Assert that at least one compatibility issue is found.
        self.assertTrue(compatibility_issues(old_schema, new_schema))

# Run the test suite when this file is executed directly.
if __name__ == "__main__":
    # Execute all tests with verbose output.
    unittest.main(verbosity=2)

# Tests for source-coordinate idempotency and quarantine-key determinism.
import unittest

from scripts.pipeline.run_payment_pipeline import bronze_key, quarantine_key, safe_event_hash


class Stage19ResilienceTests(unittest.TestCase):
    def test_bronze_key_is_deterministic_for_same_source_coordinates(self):
        first = bronze_key("global-banking.payment.events.v1", 0, 42)
        second = bronze_key("global-banking.payment.events.v1", 0, 42)
        self.assertEqual(first, second)

    def test_different_source_offset_produces_a_different_bronze_key(self):
        first = bronze_key("global-banking.payment.events.v1", 0, 42)
        second = bronze_key("global-banking.payment.events.v1", 0, 43)
        self.assertNotEqual(first, second)

    def test_quarantine_key_uses_source_coordinates(self):
        key = quarantine_key("global-banking.payment.events.v1", 2, 99)
        self.assertIn("partition=2", key)
        self.assertIn("offset=99", key)
        self.assertIn("quarantine/", key)

    def test_bronze_and_quarantine_keys_do_not_expose_event_identity(self):
        for key in (
            bronze_key("payments", 0, 7),
            quarantine_key("payments", 0, 7),
        ):
            self.assertNotIn("GBG-TST-EVT", key)
            self.assertNotIn("customer", key.lower())

    def test_event_hash_is_stable_and_one_way_shaped(self):
        value = safe_event_hash("GBG-TST-EVT-0001")
        self.assertEqual(value, safe_event_hash("GBG-TST-EVT-0001"))
        self.assertEqual(len(value), 24)
        self.assertNotIn("GBG-TST-EVT-0001", value)


if __name__ == "__main__":
    unittest.main(verbosity=2)

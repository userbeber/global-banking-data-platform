# Negative tests for critical payment data-quality and reconciliation controls.
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / "src"))
from global_banking_pipeline.transform import build_parquet_outputs


def payment(event_id="GBG-TST-EVT-1", amount=1200, currency="EUR"):
    return {"event_id": event_id, "currency_code": currency, "amount_minor_units": amount}


class Stage19DataQualityTests(unittest.TestCase):
    def run_invalid_batch(self, events):
        with tempfile.TemporaryDirectory() as directory:
            output_dir = Path(directory)
            with self.assertRaises(ValueError):
                build_parquet_outputs(events, output_dir, "stage19-invalid-run")
            self.assertFalse((output_dir / "gold-payment-currency-summary.parquet").exists())

    def test_duplicate_event_id_is_rejected_before_gold(self):
        self.run_invalid_batch([payment(amount=1200), payment(amount=1800)])

    def test_negative_amount_is_rejected_before_gold(self):
        self.run_invalid_batch([payment(amount=-1)])

    def test_non_numeric_amount_is_rejected_before_gold(self):
        self.run_invalid_batch([payment(amount="not-a-number")])

    def test_invalid_currency_is_rejected_before_gold(self):
        self.run_invalid_batch([payment(currency="EU")])

    def test_empty_batch_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "empty event batch"):
                build_parquet_outputs([], Path(directory), "stage19-empty-run")


if __name__ == "__main__":
    unittest.main(verbosity=2)

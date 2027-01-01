"""Offline tests for Stage 22 orchestration policies and DAG contracts."""

from __future__ import annotations

import ast
import json
from datetime import date
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

import sys
sys.path.insert(0, str(ROOT / "src"))

from global_banking_orchestration.policy import (  # noqa: E402
    AIRFLOW_VERSION,
    calculate_pending_messages,
    validate_backfill_window,
    validate_batch_parameters,
)


class BatchParameterTests(unittest.TestCase):
    def test_default_sized_batch_is_valid(self):
        validate_batch_parameters(10, 20)

    def test_maximum_batch_is_valid(self):
        validate_batch_parameters(500, 120)

    def test_zero_messages_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_batch_parameters(0, 20)

    def test_batch_above_limit_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_batch_parameters(501, 20)

    def test_boolean_is_not_accepted_as_integer(self):
        with self.assertRaises(ValueError):
            validate_batch_parameters(True, 20)

    def test_idle_timeout_outside_policy_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_batch_parameters(1, 121)


class KafkaBacklogPolicyTests(unittest.TestCase):
    def test_no_committed_offset_uses_earliest_available(self):
        self.assertEqual(calculate_pending_messages(5, 9, None), 4)

    def test_committed_offset_counts_only_uncommitted_records(self):
        self.assertEqual(calculate_pending_messages(0, 10, 7), 3)

    def test_retention_floor_moves_effective_offset_forward(self):
        self.assertEqual(calculate_pending_messages(8, 10, 2), 2)

    def test_no_backlog_returns_zero(self):
        self.assertEqual(calculate_pending_messages(0, 10, 10), 0)

    def test_invalid_watermark_order_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_pending_messages(10, 9, 9)


class BackfillPolicyTests(unittest.TestCase):
    def test_valid_window_is_planning_only(self):
        result = validate_backfill_window(
            "2026-12-01", "2026-12-07", today=date(2026, 12, 31)
        )
        self.assertEqual(result["calendar_days"], 7)
        self.assertFalse(result["execution_enabled"])
        self.assertEqual(result["status"], "planning_only")

    def test_future_window_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_backfill_window(
                "2027-01-01", "2027-01-02", today=date(2026, 12, 31)
            )

    def test_window_longer_than_limit_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_backfill_window(
                "2026-11-01", "2026-12-02", today=date(2026, 12, 31)
            )

    def test_end_before_start_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_backfill_window(
                "2026-12-10", "2026-12-01", today=date(2026, 12, 31)
            )

    def test_non_iso_dates_are_rejected(self):
        with self.assertRaises(ValueError):
            validate_backfill_window("01/12/2026", "07/12/2026", today=date(2026, 12, 31))


class PackageContractTests(unittest.TestCase):
    def test_airflow_version_is_pinned(self):
        self.assertEqual(AIRFLOW_VERSION, "3.4.1")
        policy = json.loads(
            (ROOT / "config/orchestration/orchestration-policy.json").read_text()
        )
        self.assertEqual(policy["airflow_version"], AIRFLOW_VERSION)
        self.assertEqual(policy["runtime"]["parallelism"], 1)

    def test_dags_are_paused_and_batch_has_catchup_disabled(self):
        for name in (
            "global_banking_payment_pipeline.py",
            "global_banking_payment_smoke.py",
        ):
            path = ROOT / "orchestration/airflow/dags" / name
            tree = ast.parse(path.read_text(encoding="utf-8"))
            dag_calls = [
                node for node in ast.walk(tree)
                if isinstance(node, ast.Call)
                and ((isinstance(node.func, ast.Name) and node.func.id == "dag")
                     or (isinstance(node.func, ast.Attribute) and node.func.attr == "dag"))
            ]
            self.assertEqual(len(dag_calls), 1)
            keywords = {item.arg: item.value for item in dag_calls[0].keywords}
            self.assertIsInstance(keywords["catchup"], ast.Constant)
            self.assertFalse(keywords["catchup"].value)
            self.assertTrue(keywords["is_paused_upon_creation"].value)

    def test_smoke_publish_has_no_retry(self):
        path = ROOT / "orchestration/airflow/dags/global_banking_payment_smoke.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        publish_defs = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef) and node.name == "publish_synthetic_fixture_task"
        ]
        self.assertEqual(len(publish_defs), 1)
        decorator = publish_defs[0].decorator_list[0]
        keywords = {item.arg: item.value for item in decorator.keywords}
        self.assertEqual(keywords["retries"].value, 0)

    def test_batch_dag_uses_readiness_sensor(self):
        path = ROOT / "orchestration/airflow/dags/global_banking_payment_pipeline.py"
        source = path.read_text(encoding="utf-8")
        self.assertIn("@task.sensor", source)
        self.assertIn('mode="reschedule"', source)
        self.assertIn("check-topic-backlog.py", source)

    def test_airflow_runtime_binds_loopback_and_one_slot(self):
        path = ROOT / "scripts/orchestration/airflow-env.sh"
        source = path.read_text(encoding="utf-8")
        self.assertIn('AIRFLOW__API__HOST="127.0.0.1"', source)
        self.assertIn('AIRFLOW__CORE__PARALLELISM="1"', source)
        self.assertIn('artifacts/stage22/airflow-home', source)

    def test_memory_guard_matches_documented_four_gibibyte_gate(self):
        policy = json.loads(
            (ROOT / "config/orchestration/orchestration-policy.json").read_text()
        )
        script = (ROOT / "scripts/orchestration/start-local.sh").read_text()
        self.assertEqual(policy["runtime"]["minimum_available_memory_mb"], 4096)
        self.assertIn("STAGE22_MIN_AVAILABLE_MB:-4096", script)

    def test_airflow_install_isolated_from_project_venv(self):
        source = (ROOT / "scripts/orchestration/install-airflow.sh").read_text()
        runtime_source = (ROOT / "scripts/orchestration/airflow-env.sh").read_text()
        self.assertIn("GLOBAL_BANKING_AIRFLOW_VENV", source)
        self.assertIn("artifacts/stage22/airflow-venv", runtime_source)
        self.assertIn("constraints-${AIRFLOW_VERSION}/constraints-3.14.txt", source)
        self.assertIn("apache-airflow==${AIRFLOW_VERSION}", source)


if __name__ == "__main__":
    unittest.main(verbosity=2)

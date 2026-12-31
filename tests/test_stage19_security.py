# Security regression tests for local settings and repository data protections.
import os
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from global_banking_pipeline.settings import load_settings
from global_banking_ci.artifacts import is_protected_tracked_path


class Stage19SecurityTests(unittest.TestCase):
    def make_env(self, directory):
        env_dir = Path(directory) / "infra/local"
        env_dir.mkdir(parents=True)
        env_file = env_dir / ".env"
        env_file.write_text(
            "SEAWEEDFS_ACCESS_KEY=STAGE19_FAKE_ACCESS_MARKER\n"
            "SEAWEEDFS_SECRET_KEY=STAGE19_FAKE_SECRET_MARKER\n"
            "S3_BUCKET=stage19-test-bucket\n",
            encoding="utf-8",
        )
        return env_file

    def test_settings_repr_redacts_object_store_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            self.make_env(directory)
            with patch.dict(os.environ, {}, clear=True):
                settings = load_settings(Path(directory))
            representation = repr(settings)
            self.assertNotIn("STAGE19_FAKE_ACCESS_MARKER", representation)
            self.assertNotIn("STAGE19_FAKE_SECRET_MARKER", representation)
            self.assertEqual(settings.s3_access_key, "STAGE19_FAKE_ACCESS_MARKER")
            self.assertEqual(settings.s3_secret_key, "STAGE19_FAKE_SECRET_MARKER")

    def test_process_environment_overrides_local_env_values(self):
        with tempfile.TemporaryDirectory() as directory:
            self.make_env(directory)
            with patch.dict(os.environ, {
                "SEAWEEDFS_ACCESS_KEY": "PROCESS_FAKE_ACCESS",
                "SEAWEEDFS_SECRET_KEY": "PROCESS_FAKE_SECRET",
            }, clear=True):
                settings = load_settings(Path(directory))
            self.assertEqual(settings.s3_access_key, "PROCESS_FAKE_ACCESS")
            self.assertEqual(settings.s3_secret_key, "PROCESS_FAKE_SECRET")

    def test_missing_credentials_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.dict(os.environ, {}, clear=True):
                with self.assertRaisesRegex(RuntimeError, "credentials are missing"):
                    load_settings(Path(directory))

    def test_populated_local_env_is_git_ignored(self):
        result = subprocess.run(
            ["git", "check-ignore", "-q", "infra/local/.env"],
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(result.returncode, 0)

    def test_delivery_artifact_policy_blocks_sensitive_and_generated_paths(self):
        protected = [
            "infra/local/.env", ".aws/credentials", ".ssh/id_rsa",
            "infra/terraform.tfstate", "data/raw/payments.csv",
            "artifacts/run/report.json", "private/client.pem",
        ]
        for path in protected:
            with self.subTest(path=path):
                self.assertTrue(is_protected_tracked_path(path))

    def test_safe_templates_and_synthetic_fixtures_remain_allowed(self):
        allowed = [
            ".env.example", "infra/local/.env.example",
            "data/testing/golden/payment-events.json",
            "schemas/json/payment-event-v1.schema.json",
        ]
        for path in allowed:
            with self.subTest(path=path):
                self.assertFalse(is_protected_tracked_path(path))


if __name__ == "__main__":
    unittest.main(verbosity=2)

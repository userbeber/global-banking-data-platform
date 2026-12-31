"""Unit tests for Stage 18 delivery-artifact safety controls."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

# Add the repository source directory to the import path.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_ci.artifacts import (  # noqa: E402
    is_protected_tracked_path,
    protected_tracked_paths,
    render_manifest,
)


class DeliveryArtifactSafetyTests(unittest.TestCase):
    # Permit the documented example template but reject populated local dotenv files.
    def test_env_example_allowed_and_populated_env_blocked(self) -> None:
        self.assertFalse(is_protected_tracked_path("infra/local/.env.example"))
        self.assertTrue(is_protected_tracked_path("infra/local/.env"))
        self.assertTrue(is_protected_tracked_path(".env.production"))
        self.assertTrue(is_protected_tracked_path(".envrc"))
        self.assertTrue(is_protected_tracked_path("infra/local/.env-backup"))

    # Reject private keys and certificate containers from source bundles.
    def test_private_key_material_is_blocked(self) -> None:
        self.assertTrue(is_protected_tracked_path("certs/client.pem"))
        self.assertTrue(is_protected_tracked_path("keys/signing.key"))
        self.assertTrue(is_protected_tracked_path("secrets/client.p12"))

    # Reject Terraform state, plan files and provider working directories.
    def test_terraform_state_and_working_directory_are_blocked(self) -> None:
        self.assertTrue(is_protected_tracked_path("terraform.tfstate"))
        self.assertTrue(is_protected_tracked_path("terraform.tfstate.backup"))
        self.assertTrue(is_protected_tracked_path("infra/main.tfplan"))
        self.assertTrue(is_protected_tracked_path("infra/.terraform/providers.lock"))
        self.assertTrue(is_protected_tracked_path("infra/terraform.tfvars"))

    # Reject generated datasets, local databases and local output folders.
    def test_generated_data_and_local_outputs_are_blocked(self) -> None:
        self.assertTrue(is_protected_tracked_path("artifacts/run/report.json"))
        self.assertTrue(is_protected_tracked_path("logs/pipeline.log"))
        self.assertTrue(is_protected_tracked_path("data/gold/payments.parquet"))
        self.assertTrue(is_protected_tracked_path("data/raw/transactions.csv"))
        self.assertTrue(is_protected_tracked_path("local/banking_dev.sqlite"))
        self.assertTrue(is_protected_tracked_path(".aws/credentials"))

    # Retain application code, schemas, diagrams and synthetic contract fixtures.
    def test_project_source_and_synthetic_fixtures_are_allowed(self) -> None:
        self.assertFalse(is_protected_tracked_path("src/global_banking_pipeline/transform.py"))
        self.assertFalse(is_protected_tracked_path("schemas/json/payment-event-v1.schema.json"))
        self.assertFalse(is_protected_tracked_path("data/contracts/examples/payment-event-v1-valid.json"))

    # Report every forbidden path so a build cannot silently omit a risky file.
    def test_protected_path_collection(self) -> None:
        blocked = protected_tracked_paths(
            ["README.md", "infra/local/.env", "data/raw/sample.parquet"]
        )
        self.assertEqual(blocked, ("infra/local/.env", "data/raw/sample.parquet"))

    # Ensure the manifest carries the exact immutable source revision.
    def test_manifest_contains_commit_and_archive_metadata(self) -> None:
        manifest = render_manifest(
            repository="global-banking-data-platform",
            ref="refs/heads/main",
            commit_sha="a" * 40,
            commit_timestamp="2026-12-31T00:00:00+00:00",
            archive_name="global-banking-data-platform-main-123456789abc.zip",
        )
        self.assertIn("commit=" + "a" * 40, manifest)
        self.assertIn("ref=refs/heads/main", manifest)
        self.assertIn("artifact_type=source-only; no deployment performed", manifest)
        self.assertIn("global-banking-data-platform-main-123456789abc.zip", manifest)

    # Reject an invalid commit identifier rather than writing a misleading manifest.
    def test_manifest_rejects_invalid_commit_sha(self) -> None:
        with self.assertRaises(ValueError):
            render_manifest("repo", "refs/heads/main", "not-a-sha", "now", "source.zip")


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Unit tests for Stage 21 deployment-manifest safety and promotion policy."""

# Import standard-library test and copy helpers.
from copy import deepcopy
import sys
from pathlib import Path
import unittest

# Add the repository source directory to the Python import path.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

# Import the Stage 21 deployment manifest validator.
from global_banking_deployment.manifest import validate_deployment_manifest


class DeploymentManifestTests(unittest.TestCase):
    """Cover local deployment evidence and higher-environment promotion gates."""

    def setUp(self):
        # Define one complete local deployment receipt with synthetic validation evidence.
        self.manifest = {
            "schema_version": "1.0",
            "deployment_id": "local-20261231-001",
            "environment": "local",
            "deployment_mode": "docker-compose-and-host-python",
            "release_version": "0.1.0-dev",
            "git_commit": "a" * 40,
            "artifact_sha256": None,
            "deployed_at_utc": "2026-12-31T21:00:00Z",
            "outcome": "succeeded",
            "components": {
                "seaweedfs": {"volume": "gbg-seaweedfs-data", "status": "healthy"},
                "redpanda": {"volume": "gbg-redpanda-data", "status": "healthy"},
                "payment_pipeline": {"status": "passed"},
            },
            "validation": {
                "unit_tests": "passed",
                "compose_config": "passed",
                "infrastructure_health": "passed",
                "pipeline_smoke": "passed",
            },
            "approvals": {
                "release_manager": "not-required-local",
                "operations_owner": "not-required-local",
            },
            "persistence_safety": {
                "postgres_touched": False,
                "named_volumes_deleted": False,
            },
            "rollback": {"strategy": "stop-local-services-preserve-volumes"},
        }

    def test_complete_local_manifest_passes(self):
        # A complete successful local deployment receipt should pass validation.
        self.assertEqual(validate_deployment_manifest(self.manifest), [])

    def test_root_must_be_json_object(self):
        # Reject arrays and scalar values at the manifest root.
        self.assertIn("Deployment manifest root must be a JSON object.", validate_deployment_manifest([]))

    def test_release_version_must_follow_semver(self):
        # Deployment evidence must identify a complete, unambiguous component version.
        invalid = deepcopy(self.manifest)
        invalid["release_version"] = "01.2.3"
        self.assertTrue(any("Semantic Versioning" in item for item in validate_deployment_manifest(invalid)))

    def test_full_git_commit_sha_is_required(self):
        # A short Git hash cannot provide full deployment provenance.
        invalid = deepcopy(self.manifest)
        invalid["git_commit"] = "a1b2c3d"
        self.assertTrue(any("full 40-character" in item for item in validate_deployment_manifest(invalid)))

    def test_utc_timestamp_is_required(self):
        # A local offset timestamp is not accepted as UTC evidence.
        invalid = deepcopy(self.manifest)
        invalid["deployed_at_utc"] = "2026-12-31T22:00:00+01:00"
        self.assertTrue(any("UTC timestamp" in item for item in validate_deployment_manifest(invalid)))

    def test_succeeded_outcome_requires_all_validation_gates(self):
        # A successful outcome cannot conceal a failed pipeline smoke test.
        invalid = deepcopy(self.manifest)
        invalid["validation"]["pipeline_smoke"] = "failed"
        self.assertTrue(any("pipeline_smoke='passed'" in item for item in validate_deployment_manifest(invalid)))

    def test_local_deployment_must_not_touch_postgres(self):
        # The protected database must remain outside the local deployment boundary.
        invalid = deepcopy(self.manifest)
        invalid["persistence_safety"]["postgres_touched"] = True
        self.assertTrue(any("postgres_touched=false" in item for item in validate_deployment_manifest(invalid)))

    def test_local_deployment_must_not_delete_named_volumes(self):
        # Persistent volumes must be preserved by this stage.
        invalid = deepcopy(self.manifest)
        invalid["persistence_safety"]["named_volumes_deleted"] = True
        self.assertTrue(any("named_volumes_deleted=false" in item for item in validate_deployment_manifest(invalid)))

    def test_local_services_must_use_expected_named_volumes(self):
        # Local deployment evidence must retain the exact Stage 15 named data volumes.
        invalid = deepcopy(self.manifest)
        invalid["components"]["redpanda"]["volume"] = "unexpected-volume"
        self.assertTrue(any("components.redpanda.volume" in item for item in validate_deployment_manifest(invalid)))

    def test_rollback_strategy_is_required(self):
        # Every completed deployment needs an explicit recovery strategy.
        invalid = deepcopy(self.manifest)
        invalid["rollback"]["strategy"] = " "
        self.assertTrue(any("rollback.strategy" in item for item in validate_deployment_manifest(invalid)))

    def test_credential_like_manifest_fields_are_rejected(self):
        # Deployment evidence must never contain local secrets or credentials.
        invalid = deepcopy(self.manifest)
        invalid["components"]["seaweedfs"]["secret_key"] = "do-not-store"
        self.assertTrue(any("Credential-like fields" in item for item in validate_deployment_manifest(invalid)))

    def test_non_local_environment_requires_sha256_and_approvals(self):
        # A staging deployment must be tied to an immutable artifact and approved by both roles.
        invalid = deepcopy(self.manifest)
        invalid["environment"] = "staging"
        invalid["deployment_mode"] = "approved-cloud-deployment"
        invalid["artifact_sha256"] = None
        invalid["approvals"] = {"release_manager": "pending", "operations_owner": "pending"}
        errors = validate_deployment_manifest(invalid)
        self.assertTrue(any("SHA-256 artifact digest" in item for item in errors))
        self.assertTrue(any("approvals.release_manager='approved'" in item for item in errors))
        self.assertTrue(any("approvals.operations_owner='approved'" in item for item in errors))

    def test_non_local_cloud_manifest_passes_with_immutable_digest_and_approvals(self):
        # A staging evidence record passes when immutable artifact and approval gates are satisfied.
        valid = deepcopy(self.manifest)
        valid["environment"] = "staging"
        valid["deployment_mode"] = "approved-cloud-deployment"
        valid["artifact_sha256"] = "b" * 64
        valid["approvals"] = {"release_manager": "approved", "operations_owner": "approved"}
        self.assertEqual(validate_deployment_manifest(valid), [])

    def test_unknown_environment_is_rejected(self):
        # Prevent typoed or ungoverned environment names.
        invalid = deepcopy(self.manifest)
        invalid["environment"] = "prod"
        self.assertTrue(any("environment must be" in item for item in validate_deployment_manifest(invalid)))

    def test_local_compose_mode_cannot_be_used_for_production(self):
        # Production must not claim to use the local laptop Compose topology.
        invalid = deepcopy(self.manifest)
        invalid["environment"] = "production"
        invalid["artifact_sha256"] = "c" * 64
        invalid["approvals"] = {"release_manager": "approved", "operations_owner": "approved"}
        self.assertTrue(any("restricted to the local environment" in item for item in validate_deployment_manifest(invalid)))


if __name__ == "__main__":
    unittest.main()

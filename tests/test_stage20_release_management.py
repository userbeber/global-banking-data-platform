from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from global_banking_release.manager import (
    REQUIRED_APPROVALS,
    REQUIRED_EVIDENCE,
    is_semver,
    plan_release,
    validate_manifest,
)


def valid_manifest():
    return {
        "manifest_version": 1,
        "release": {
            "version": "1.2.3-rc.1+build.7",
            "channel": "prerelease",
            "status": "approved",
            "created_at_utc": "2026-12-31T12:00:00Z",
        },
        "source": {
            "repository": "example/global-banking-data-platform",
            "git_commit": "a" * 40,
            "branch": "main",
        },
        "components": {
            "application": "1.2.3",
            "pipelines": {"payments": "1.4.0"},
            "data_contracts": {"payments": "2.0.0"},
            "schemas": {"payments": "payment-event-v4"},
            "infrastructure": "0.5.1",
            "data_quality_rules": {"payments": "3.1.0"},
            "models": {},
            "configuration": "external-secret-references-only",
        },
        "artifacts": [
            {"name": "platform.zip", "uri": "release-assets/platform.zip", "sha256": "b" * 64}
        ],
        "evidence": {
            key: {"status": "passed", "reference": f"evidence/{key}.txt"}
            for key in (
                "ci", "unit_integration_regression", "data_contracts",
                "data_quality_reconciliation", "security", "performance",
                "uat", "infrastructure",
            )
        },
        "approvals": {
            role: {"status": "approved", "identity": f"reviewer-{role}", "approved_at_utc": "2026-12-31T12:00:00Z"}
            for role in ("release_manager", "platform_owner", "data_product_owner", "security_owner")
        },
        "operations": {
            "migration_plan": "docs/migration.md",
            "rollback_plan": "docs/rollback.md",
            "runbook": "docs/runbook.md",
            "monitoring_plan": "docs/monitoring.md",
        },
    }


class SemanticVersionTests(unittest.TestCase):
    def test_valid_stable_versions(self):
        for value in ("0.1.0", "1.0.0", "2.10.3"):
            with self.subTest(value=value):
                self.assertTrue(is_semver(value))

    def test_valid_prerelease_and_build_metadata(self):
        for value in ("1.0.0-alpha", "1.0.0-rc.1", "1.0.0+build.42", "1.0.0-rc.1+sha.abc"):
            with self.subTest(value=value):
                self.assertTrue(is_semver(value))

    def test_rejects_leading_zero_core_components(self):
        for value in ("01.0.0", "1.02.0", "1.0.03"):
            with self.subTest(value=value):
                self.assertFalse(is_semver(value))

    def test_rejects_invalid_or_incomplete_versions(self):
        for value in ("1.0", "v1.0.0", "1.0.0-", "1.0.0+", "1.0.0-rc..1", "1.0.0-01"):
            with self.subTest(value=value):
                self.assertFalse(is_semver(value))


class ReleasePolicyConsistencyTests(unittest.TestCase):
    def test_json_policy_matches_automated_release_gates(self):
        policy_path = ROOT / "config" / "release" / "release-policy.json"
        policy = json.loads(policy_path.read_text(encoding="utf-8"))

        self.assertEqual(
            policy["required_evidence"],
            list(REQUIRED_EVIDENCE),
        )
        self.assertEqual(
            policy["required_approval_roles"],
            list(REQUIRED_APPROVALS),
        )


class ReleaseManifestTests(unittest.TestCase):
    def test_complete_manifest_passes_release_readiness(self):
        self.assertEqual(validate_manifest(valid_manifest()), [])

    def test_manifest_rejects_invalid_version(self):
        manifest = valid_manifest()
        manifest["release"]["version"] = "1.02.0"
        self.assertTrue(any("release.version" in error for error in validate_manifest(manifest)))

    def test_manifest_rejects_unpopulated_component_placeholder(self):
        manifest = valid_manifest()
        manifest["components"]["application"] = "REPLACE_WITH_VERSION"
        self.assertTrue(any("components.application" in error for error in validate_manifest(manifest)))

    def test_manifest_rejects_channel_mismatch(self):
        manifest = valid_manifest()
        manifest["release"]["channel"] = "stable"
        self.assertTrue(any("stable/hotfix channel" in error for error in validate_manifest(manifest)))

    def test_manifest_requires_utc_timestamp(self):
        manifest = valid_manifest()
        manifest["release"]["created_at_utc"] = "2026-12-31T12:00:00+01:00"
        self.assertTrue(any("ISO-8601 UTC" in error for error in validate_manifest(manifest)))

    def test_manifest_requires_full_commit_sha(self):
        manifest = valid_manifest()
        manifest["source"]["git_commit"] = "abc123"
        self.assertTrue(any("40-character" in error for error in validate_manifest(manifest)))

    def test_manifest_requires_sha256_artifact_digest(self):
        manifest = valid_manifest()
        manifest["artifacts"][0]["sha256"] = "bad-digest"
        self.assertTrue(any("SHA-256" in error for error in validate_manifest(manifest)))

    def test_failed_quality_gate_blocks_release(self):
        manifest = valid_manifest()
        manifest["evidence"]["data_quality_reconciliation"]["status"] = "failed"
        self.assertTrue(any("data_quality_reconciliation.status" in error for error in validate_manifest(manifest)))

    def test_pending_approval_blocks_release(self):
        manifest = valid_manifest()
        manifest["approvals"]["security_owner"]["status"] = "pending"
        self.assertTrue(any("security_owner.status" in error for error in validate_manifest(manifest)))

    def test_wrong_branch_blocks_standard_release(self):
        manifest = valid_manifest()
        manifest["source"]["branch"] = "feat/change"
        self.assertTrue(any("source.branch" in error for error in validate_manifest(manifest)))

    def test_missing_rollback_plan_blocks_release(self):
        manifest = valid_manifest()
        manifest["operations"]["rollback_plan"] = "REPLACE_WITH_PATH"
        self.assertTrue(any("operations.rollback_plan" in error for error in validate_manifest(manifest)))

    def test_manifest_root_must_be_object(self):
        self.assertTrue(validate_manifest(["not", "an", "object"]))


class ReadOnlyReleasePlanTests(unittest.TestCase):
    @patch("global_banking_release.manager.find_repo_root", return_value=Path("/repo"))
    @patch("global_banking_release.manager._git")
    def test_plan_passes_for_clean_synchronized_main_and_existing_tag_absent(self, git_mock, _root_mock):
        git_mock.side_effect = ["main", "", "a" * 40, "a" * 40, "", ""]
        result = plan_release("0.1.0-rc.1", Path("/repo"))
        self.assertEqual(result["commit"], "a" * 40)
        self.assertEqual(result["tag"], "v0.1.0-rc.1")
        self.assertIn("DRY RUN ONLY", result["action"])

    @patch("global_banking_release.manager.find_repo_root", return_value=Path("/repo"))
    @patch("global_banking_release.manager._git", return_value="feat/not-main")
    def test_plan_rejects_non_main_branch(self, _git_mock, _root_mock):
        with self.assertRaisesRegex(RuntimeError, "requires branch 'main'"):
            plan_release("1.0.0", Path("/repo"))

    def test_plan_rejects_invalid_version_before_git_access(self):
        with self.assertRaisesRegex(ValueError, "Invalid SemVer"):
            plan_release("v1.0.0", Path("/repo"))


if __name__ == "__main__":
    unittest.main()

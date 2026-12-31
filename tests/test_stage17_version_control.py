"""Unit tests for Stage 17 version-control policy."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_governance.policy import (  # noqa: E402
    validate_branch_name,
    validate_commit_subject,
    validate_release_tag,
)


class BranchPolicyTests(unittest.TestCase):
    def test_main_is_allowed(self) -> None:
        self.assertTrue(validate_branch_name("main")[0])

    def test_feature_branch_is_allowed(self) -> None:
        self.assertTrue(validate_branch_name("feat/payment-reconciliation")[0])

    def test_feature_branch_with_underscore_is_rejected(self) -> None:
        self.assertFalse(validate_branch_name("feat/payment_reconciliation")[0])

    def test_feature_branch_with_dot_is_rejected(self) -> None:
        self.assertFalse(validate_branch_name("feat/payment.reconciliation")[0])

    def test_semver_release_branch_is_allowed(self) -> None:
        self.assertTrue(validate_branch_name("release/v1.0.0")[0])

    def test_invalid_release_branch_is_rejected(self) -> None:
        self.assertFalse(validate_branch_name("release/latest")[0])

    def test_unknown_branch_prefix_is_rejected(self) -> None:
        self.assertFalse(validate_branch_name("feature/payment-reconciliation")[0])

    def test_uppercase_branch_is_rejected(self) -> None:
        self.assertFalse(validate_branch_name("feat/Payment-Reconciliation")[0])

    def test_branch_without_slug_is_rejected(self) -> None:
        self.assertFalse(validate_branch_name("fix/")[0])


class CommitPolicyTests(unittest.TestCase):
    def test_conventional_commit_is_allowed(self) -> None:
        self.assertTrue(validate_commit_subject("feat(pipeline): add payment deduplication")[0])

    def test_commit_without_type_is_rejected(self) -> None:
        self.assertFalse(validate_commit_subject("added some changes")[0])

    def test_unknown_commit_type_is_rejected(self) -> None:
        self.assertFalse(validate_commit_subject("feature: add capability")[0])

    def test_summary_over_72_characters_is_rejected(self) -> None:
        subject = "feat: " + ("x" * 73)
        self.assertFalse(validate_commit_subject(subject)[0])

    def test_subject_over_100_characters_is_rejected(self) -> None:
        subject = "feat(scope): " + ("x" * 90)
        self.assertFalse(validate_commit_subject(subject)[0])


class ReleaseTagPolicyTests(unittest.TestCase):
    def test_semver_tag_is_allowed(self) -> None:
        self.assertTrue(validate_release_tag("v1.2.3")[0])

    def test_semver_prerelease_tag_is_allowed(self) -> None:
        self.assertTrue(validate_release_tag("v1.2.3-rc.1")[0])

    def test_tag_without_v_prefix_is_rejected(self) -> None:
        self.assertFalse(validate_release_tag("1.2.3")[0])

    def test_non_semver_tag_is_rejected(self) -> None:
        self.assertFalse(validate_release_tag("v1.2")[0])


if __name__ == "__main__":
    unittest.main()

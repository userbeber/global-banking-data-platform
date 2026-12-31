# 08 — Hotfix, withdrawal and superseding releases

## Hotfix procedure

1. Open/identify the incident and assess affected data products, consumers and financial/business impact.
2. Identify the exact last-known-good stable tag and affected release.
3. Create a short-lived, governed fix branch using the repository's Stage 17 branch naming policy. Do not modify protected `main` directly.
4. Implement the smallest safe correction and add a regression test reproducing the incident.
5. Run applicable unit, integration, contract, data-quality, security and regression tests. Do not waive data integrity or security gates because the work is urgent.
6. Review migration, replay, reconciliation and rollback/recovery implications.
7. Obtain risk-based approvals, record the incident/change reference, and prepare a complete manifest.
8. Increment the correct version. A backward-compatible production bug fix is normally a PATCH increment for the affected component's SemVer contract.
9. Tag and publish a new release. Never move or recreate the original release tag.
10. Merge/backport the fix to current `main` so the defect does not reappear in the next release.
11. Record follow-up actions, root-cause analysis and monitoring updates.

## Release withdrawal

If a published release is unsafe or invalid, do not delete evidence or retag. Mark the release withdrawn/yanked according to repository policy, explain the impact and affected consumers, identify a safe replacement, and link the incident/change record. Preserve the manifest, tag and artifact digest for audit.

## Superseding release

A correction is a new release with a new version and digest. The release notes must explain what is superseded and any required consumer action. Release notes must not conceal a known data-quality or security issue.

# 04 — Release manifest and artifact package

## Manifest is the release bill of materials

The manifest is the machine-readable record of what is being released. Start from `config/release/release-manifest.template.json`. Populate it from real build outputs and approved records; do not copy example values blindly.

Required identity:

- release version, type/channel, creation time and repository;
- exact source commit and source branch;
- independent versions of application, pipelines, contracts, schemas, infrastructure, DQ rules and models;
- configuration references only (never secret values);
- artifact names, locations and SHA-256 digests;
- validation evidence with status and durable reference;
- approvals with actual approver identity and UTC timestamp;
- migration, rollback/recovery, runbook and monitoring references.

## Data-platform specific release content

A banking data-platform release must describe more than application code. Include:

- pipeline/package version and execution dependencies;
- data contract and schema versions, compatibility outcome and affected consumers;
- DQ rule-set version, regression results, record-count checks and financial reconciliation evidence where in scope;
- model and feature versions when ML components change;
- Terraform module/configuration version and reviewed plan when infrastructure changes;
- migration scripts and ordering, backfill/replay strategy, checkpoint/watermark implications, and expected data impact;
- configuration reference names, without values, for environment-specific secrets and endpoints.

## Artifact bundle

Recommended release assets:

1. source or deployable package built from the approved commit;
2. release manifest;
3. release notes and operator runbook;
4. SHA-256 checksum file;
5. SBOM (Software Bill of Materials), where tooling and package format support it;
6. build provenance/attestation, where configured;
7. test, data-quality, security and performance evidence references;
8. migration and rollback/recovery instructions.

A checksum proves that bytes match a digest; it does not prove the artifact is safe. An SBOM inventories components; it does not prove absence of vulnerabilities. Provenance links an artifact to its build process; it is not a security certification.

## Never package

`infra/local/.env`, credentials, private keys, Terraform state, Terraform working directories, Docker volumes, local database files, real customer/payment data, raw local object-store data, developer virtual environments, caches, or unrelated generated artifacts. Reuse the safety controls established in Stage 18 when producing any delivery archive.

## Immutability

Once published, do not replace an asset under the same release version. If an artifact is wrong, withdraw/supersede the release and issue a new version. Preserve the manifest and digest for audit.

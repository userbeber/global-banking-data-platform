# 07 — Security Architecture

## 1. Security objectives

Protect confidentiality, integrity, availability, privacy and evidentiary integrity. Apply defense in depth and least privilege across sources, transport, storage, processing, serving, CI/CD and operations.

## 2. Identity and access

- Federated human identity and MFA in the AWS target.
- Workload-specific roles and short-lived credentials.
- Least privilege with explicit deny boundaries.
- Separate deployer, runtime, reader, steward and auditor roles.
- Attribute/tag/region-aware access where supported and justified.
- Periodic access recertification and prompt revocation.
- No shared administrator credentials or credentials in Git.

## 3. Data protection

Classify data as Public, Internal, Confidential, Restricted or equivalent approved enterprise labels. Use encryption in transit and at rest, managed key rotation, tokenization/pseudonymization and masking according to risk. Store direct identifiers in a restricted identity zone; use surrogate/token IDs in broad analytical products where possible.

## 4. Banking-specific sensitive areas

- Cardholder data: avoid ingesting PAN or sensitive authentication data in this portfolio. If a real use case requires cardholder data, define a PCI DSS-scoped environment and approved controls; do not claim compliance from this design.
- AML and suspicious activity data: apply strict need-to-know access, audit and jurisdiction-specific confidentiality controls.
- Customer identity and KYC: separate direct identifiers and document references from broad customer analytics.
- Credit data: restrict sensitive attributes and document permitted purpose and fairness controls.
- Authentication and secrets: use a secret manager in AWS; use synthetic credentials locally.

## 5. Application security

Threat-model ingestion endpoints, schema registry, brokers, object storage, orchestrator, transformation images, CI runners and serving APIs. Validate inputs, pin and scan dependencies, use signed or provenance-aware artifacts where feasible, run container scanning, and restrict egress.

## 6. Audit and security monitoring

Capture identity activity, policy changes, data access, administrative actions, secret access, deployment events and sensitive exports. Use immutable or protected audit storage with retention and alerting. Correlate logs with workload, environment, data product and request/run IDs.

## 7. Privacy and residency

For every dataset, record purpose, legal basis/authority (to be determined by the bank's legal/privacy teams), region, data subject category, sensitivity, retention, transfer restrictions and deletion/erasure procedure. Do not infer a lawful basis or claim compliance from architecture alone.

## 8. Secure SDLC

Pull request review, unit/integration tests, SAST, dependency and secret scanning, container/image scanning, IaC scanning, policy checks, SBOM generation where practical, artifact versioning and deployment approvals. Security failures block release according to defined severity policy.

## 9. Security incident response

Define detection, triage, containment, evidence preservation, privacy/legal escalation, credential rotation, recovery, notification decision ownership and lessons learned. This portfolio supplies a runbook template; real incident notification obligations must be set by competent legal/compliance teams.

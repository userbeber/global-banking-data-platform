# 06 — Data Classification and Handling Standard

## Classification tiers

- **Public:** approved for unrestricted external disclosure.
- **Internal:** non-public business information with limited operational sensitivity.
- **Confidential:** sensitive business, financial, operational or partner information.
- **Restricted:** highly sensitive identity, authentication, financial-account, transaction, investigation or similarly protected information.

The organization must approve final tier definitions and map them to local legal/regulatory categories. Classification is not a substitute for a legal determination.

## Required handling dimensions

Classify datasets and sensitive columns. Record purpose, jurisdictions, residency constraints, encryption requirement, tokenization/masking requirement, access group, export restrictions, retention schedule and approved sharing routes.

## Safe development

Only synthetic fixtures are permitted in this local portfolio. Test data must be generated, non-identifying and clearly marked. Do not copy production extracts to laptops, Git repositories, logs, screenshots or issue trackers.

## Enforcement

Ingestion validates approved source and classification metadata. Storage applies encryption, access boundaries and masking/tokenization. Query and export paths enforce authorization and audit. Monitoring detects anomalous access and policy violations. Release gates reject assets without classification and owner metadata.

## Review

Reclassify when purpose, data content, source, jurisdiction, linkage risk or sharing context changes.

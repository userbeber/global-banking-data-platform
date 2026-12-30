# ADR-0015: Enterprise Data Governance and Control Plane

- **Status:** Proposed for architecture review
- **Date:** 2026-12-30
- **Decision owners:** Chief Data Office, Enterprise Architecture, Information Security, Privacy, Risk and Compliance
- **Related stages:** 3, 7, 9, 10, 11, 12, 13 and 14

## Context

The Global Banking Group platform spans multiple jurisdictions, source systems, data domains and risk-sensitive data products. Pipeline correctness alone is insufficient: the bank must know who owns each asset, what the data means, how it may be used, how it is protected, whether it is fit for purpose, how it is operating and what it costs.

## Decision

Adopt a federated governance model with central policy and domain-level accountability. Product owners are accountable for product outcomes; data owners approve domain policies and access; stewards maintain definitions and quality rules; platform teams implement common controls; security, privacy, risk and compliance provide independent oversight.

Implement governance as a cross-cutting control plane spanning ingestion, Bronze, Silver, Gold, product publication and consumption. Maintain machine-readable registers where practical and connect each policy to an owner, enforcement point, test and evidence artifact.

## Key design decisions

1. Use least privilege, role-based access and attribute/context conditions where required. Separate human, workload and emergency identities.
2. Classify data at dataset and field level; apply handling controls based on classification and jurisdiction.
3. Maintain business, technical and operational metadata, including lineage and ownership.
4. Define data-quality rules with dimensions, thresholds, severity, owner and remediation path.
5. Measure pipeline and product health using freshness, completeness, validity, volume, latency, availability and reconciliation indicators.
6. Attribute cloud and platform costs to products, domains, environments and accountable teams.
7. Keep legal/regulatory mapping jurisdiction-specific and approved by qualified internal functions.

## Consequences

- Governance becomes an explicit part of product design and release gates.
- Product onboarding requires ownership, classification, metadata, quality, access and cost information.
- Teams incur operational work to maintain rules, lineage, evidence and ownership registers.
- A catalog, policy engine, monitoring platform and cloud-native controls may be selected in Stage 15/16; this ADR does not claim any tool is deployed.
- The same policy model can be implemented locally with repository registers and test fixtures, then mapped to AWS services in a later deployment.

## Alternatives considered

- **Fully centralized governance:** rejected as the sole model because domain knowledge and remediation ownership sit with domain teams.
- **Fully decentralized governance:** rejected because it risks inconsistent classification, access, definitions and control evidence.
- **Tool-first governance:** rejected because buying a catalog or monitoring service does not establish decision rights or accountability.

## Open decisions

- Jurisdiction-by-jurisdiction legal basis, residency and retention schedule.
- Final enterprise catalog, lineage, policy and observability products.
- Approved risk appetite and thresholds for each data product.
- Data retention periods and deletion exceptions.
- Production cost budgets and unit-cost targets.

These decisions require named accountable owners and approval before production rollout.

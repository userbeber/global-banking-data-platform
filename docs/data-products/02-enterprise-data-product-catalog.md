# 02 — Enterprise Data Product Catalog

## 1. Portfolio overview

The portfolio contains seven data products. Shared banking entities and standards are reused, but product ownership remains aligned to business domains.

| Product ID | Product | Domain | Accountable business owner role | Primary consumers | Criticality (proposed) |
|---|---|---|---|---|---|
| DP-001 | Global Customer 360 | Customer | Global Head of Customer / Chief Customer Officer delegate | Relationship managers, service, risk, analytics, AML | Tier 1 |
| DP-002 | Global Payment Intelligence | Payments | Global Head of Payments | Payment operations, fraud, AML, finance, analytics | Tier 0 |
| DP-003 | Fraud Detection Intelligence | Financial Crime / Fraud | Global Head of Fraud | Fraud operations, payment control, risk, investigators | Tier 0 |
| DP-004 | AML Investigation Intelligence | Financial Crime / AML | Money Laundering Reporting Officer (MLRO) | AML investigators, compliance, authorized reporting teams | Tier 0 |
| DP-005 | Credit Risk Intelligence | Credit Risk | Chief Risk Officer (CRO) delegate / Global Head of Credit Risk | Credit officers, portfolio risk, finance, risk analytics | Tier 1 |
| DP-006 | Global Financial Consolidation | Finance | Chief Financial Officer (CFO) / Group Controller delegate | Finance, treasury, executive management, authorized reporting | Tier 1 |
| DP-007 | Regulatory Reporting Data Product | Regulatory Reporting | Chief Regulatory Reporting Officer / designated reporting executive | Regulatory reporting, Finance, Risk, Compliance, Internal Audit | Tier 0 |

Named people are intentionally not invented. Stage 3 role titles are the accountability placeholders until a real organization assigns individuals.

## 2. Product summary and interfaces

| Product | Core output | Main interface pattern | Key outcome |
|---|---|---|---|
| DP-001 Customer 360 | Governed party profile, identity links, relationships, accounts, KYC status, selected customer attributes | Curated tables/views and governed API | Consistent customer context with explainable identity resolution |
| DP-002 Payment Intelligence | Canonical payment lifecycle, parties, route, status, amount, currency, fees, settlement and exceptions | Event stream plus curated history | Consistent cross-border payment visibility |
| DP-003 Fraud Detection | Risk features, score, reason codes, alert, model/rule version, disposition feedback | Low-latency score/alert events plus analytical history | Timely, measurable fraud-risk decisions |
| DP-004 AML Investigation | Monitoring alerts, typology indicators, screening matches, entity/counterparty context, case events and outcomes | Restricted case datasets/API and controlled analytical views | Explainable investigation and case prioritization |
| DP-005 Credit Risk | Borrower/facility exposure, repayment, arrears, collateral references, risk grades and portfolio measures | Curated tables/views and feature datasets | Consistent credit exposure and portfolio monitoring |
| DP-006 Financial Consolidation | Ledger balances, journal movements, FX translation, entity mappings, intercompany and reconciliation results | Controlled finance tables and period-close snapshots | Reconciled multi-currency group financial view |
| DP-007 Regulatory Reporting | Approved report-ready measures, data lineage, reconciliations, adjustments, submission snapshots | Versioned controlled extracts and evidence datasets | Traceable, reproducible reporting preparation |

## 3. Shared ownership roles

Each product must have:

- **Business owner:** accountable for product purpose, policy, business acceptance, and outcome.
- **Data owner:** accountable for data access decisions, classification, and permitted use within the domain.
- **Data steward:** maintains business definitions, reference mappings, quality rules, and issue triage.
- **Data product owner:** manages roadmap, consumer requirements, product documentation, and lifecycle.
- **Technical owner:** accountable for engineering design, implementation, deployment, and technical operations.
- **Platform service owner:** accountable for shared runtime capabilities on which the product depends.

One person may hold more than one role in a smaller simulated team, but accountability must remain explicit and conflicts of interest must be documented.

## 4. Cross-product shared concepts

- Enterprise party/customer identifier and source-system identifiers.
- Account, legal entity, branch, booking entity, and country/region references.
- Payment and transaction identifiers, lifecycle states, and event-time definitions.
- ISO 4217 currency codes and explicit minor/major-unit handling.
- Country, timezone, business calendar, and legal-entity reference data.
- Effective time, record time, source event time, and ingestion time.
- Data classification, purpose, consent/legal-basis metadata where applicable, retention metadata, and lineage.

A common identifier does not imply that all domains may see all attributes. Access is governed by purpose and least privilege.

## 5. Initial product service hypotheses

The product specifications propose freshness and availability objectives for design discussion. They are not approved SLAs/SLOs. Formal service objectives will be baselined and approved in Stage 7, and implementation feasibility will be proven during engineering and testing.

| Product | Draft freshness hypothesis | Main quality control |
|---|---|---|
| DP-001 | Customer profile changes visible within 15 minutes for priority attributes; daily completeness reconciliation | Identity-link confidence, duplicate rate, mandatory attribute completeness |
| DP-002 | Payment status events available within 60 seconds of source receipt; daily lifecycle reconciliation | Lifecycle completeness, valid status transitions, amount/currency validity |
| DP-003 | Scoring/alert event produced within 5 seconds of accepted event for the defined local test profile; feedback refreshed continuously | Feature freshness, score validity, alert traceability, label quality |
| DP-004 | Monitoring signals available within 5 minutes of required upstream data availability; case updates within 1 minute | Case-event integrity, screening traceability, restricted-field access audit |
| DP-005 | Critical exposure changes within 1 hour; portfolio snapshot at approved daily cut-off | Exposure reconciliation, currency conversion controls, delinquency validity |
| DP-006 | Daily close dataset after source close and reconciliation; period-close snapshot immutable after approval | Ledger-to-subledger reconciliation, balanced journals, FX rate provenance |
| DP-007 | Reporting dataset produced by an approved reporting timetable and frozen at submission snapshot | Completeness, reconciliation, lineage, adjustments and approval traceability |

## 6. Stage 4 decision record

The selected product portfolio is seven domain-aligned products sharing enterprise identifiers, reference data, governance controls, and a common lakehouse platform. Avoid implementing each product as a separate platform or duplicating the same source ingestion without a justified boundary.

## 7. Acceptance conditions

A catalog entry is not complete until its purpose, owner, consumers, source dependencies, output interface, security classification, quality expectations, freshness hypothesis, key KPIs, and support/escalation roles are documented.

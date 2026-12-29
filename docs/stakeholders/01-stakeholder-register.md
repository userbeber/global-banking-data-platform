# 01 — Global Banking Group Stakeholder Register

## 1. Purpose and scope

This register identifies the business, technology, risk, control, and assurance stakeholders required to fund, govern, build, operate, and consume the enterprise data platform. It covers Africa, Europe, North America, and Asia-Pacific. It is a role-based model for a fictional bank; names and reporting lines must be assigned by the bank during mobilization.

The register supports the eight strategic goals in Stage 1 and four use cases in Stage 2: Cross-Border Payment Fraud Detection and AML, Global Customer 360, Global Credit Risk Management, and Global Financial Consolidation.

## 2. Stakeholder register

| ID | Stakeholder / role | Primary interest and expected outcome | Key responsibilities | Influence | Engagement |
|---|---|---|---|---|---|
| SH-01 | Group Executive Sponsor (e.g., COO or Chief Data/Transformation sponsor) | Enterprise outcomes, funding, risk appetite, strategic alignment | Sponsor the program; resolve cross-executive conflicts; approve investment gates and strategic scope | Very high | Executive steering committee; monthly status and quarterly value review |
| SH-02 | Chief Data Officer (CDO) / Head of Data | Trusted enterprise data, coherent data strategy, measurable adoption | Own enterprise data strategy and governance framework; chair Data Governance Council; arbitrate cross-domain data policy | Very high | Weekly program review; monthly council |
| SH-03 | Chief Information Officer (CIO) / Technology Executive | Secure, resilient, supportable technology and architecture | Align platform with enterprise technology strategy; sponsor engineering capacity and service operations | Very high | Steering committee; architecture and service reviews |
| SH-04 | Chief Risk Officer (CRO) and Risk Management leadership | Accurate, explainable risk exposure and control evidence | Set risk data requirements; own risk policy; approve risk reporting definitions and risk-use acceptance | Very high | Risk committee; monthly risk data review |
| SH-05 | Chief Compliance Officer / MLRO | Effective AML controls, suspicious activity workflows, regulatory obligations | Define AML policy and investigation needs; approve compliance use of data; oversee alert and case outcome definitions | Very high | AML governance; urgent escalation for material control issues |
| SH-06 | Fraud Operations Director | Actionable fraud signals, low avoidable alert burden, fast investigation | Own fraud operational outcomes, triage workflows, feedback labels, and fraud KPI acceptance | High | Daily operational dashboard; weekly fraud product review |
| SH-07 | Global Payments Business Owner | Reliable payment lifecycle, settlement visibility, cross-border customer experience | Own payment domain outcomes, event definitions, source priorities, and operational data defects | High | Payments domain council; release readiness reviews |
| SH-08 | Retail / Corporate Banking Customer Domain Owner | Consistent customer identity and relationship view | Own customer domain definitions, identity resolution policy, customer data quality, and permitted business use | High | Customer domain working group; monthly quality review |
| SH-09 | Credit Risk Domain Owner | Consistent borrower, facility, collateral, exposure, and default information | Own credit domain definitions and risk data acceptance; coordinate finance and risk consumers | High | Credit risk working group; monthly risk review |
| SH-10 | Group Finance Controller / Finance Domain Owner | Reconciled ledgers, correct FX treatment, controlled consolidation | Own chart-of-accounts mappings, accounting measures, close controls, and financial data acceptance | High | Finance data council; period-close checkpoints |
| SH-11 | Regional Data Protection / Privacy Officer | Lawful and proportionate personal-data processing; rights and retention controls | Advise on privacy requirements, transfer restrictions, DPIA needs, minimization, and retention | Very high control influence | Privacy review at design/change gates; regional consultations |
| SH-12 | Chief Information Security Officer (CISO) / Security Architecture | Confidentiality, integrity, availability, cyber-risk control | Define security standards; review threat models; approve security exceptions; oversee IAM and security monitoring controls | Very high control influence | Security architecture board; incident bridge |
| SH-13 | Enterprise / Data Architect | Coherent target architecture and standards | Maintain architecture principles, domain boundaries, integration patterns, and architecture decisions | High | Architecture review board; design reviews |
| SH-14 | Data Platform Product Owner | Usable platform capabilities and prioritized delivery | Own platform backlog, roadmap, service acceptance, stakeholder feedback, and product adoption | High | Sprint reviews; monthly product council |
| SH-15 | Data Engineering Lead | Reliable ingestion and transformation delivery | Lead engineering design and implementation; enforce coding standards, testing, lineage capture, and runbooks | High | Engineering ceremonies; change and incident reviews |
| SH-16 | Domain Data Product Owners | Valuable, documented, trusted data products | Own product purpose, users, service expectations, backlog, documentation, and release acceptance | High | Product reviews; data product operating reviews |
| SH-17 | Domain Data Owners | Business accountability for domain data | Approve definitions, critical elements, permitted use, data quality rules, and access requests within delegated authority | High | Domain governance; approval workflow |
| SH-18 | Data Stewards | Operational metadata and quality management | Maintain glossary, definitions, lineage review, quality rules, issue triage, and remediation coordination | Medium–high | Weekly steward forum; quality dashboards |
| SH-19 | Source System Owners / Application Owners | Safe source changes and dependable extraction | Own source availability, schema/change notifications, source semantics, extraction permissions, and source-side remediation | High | Source onboarding; change advisory board |
| SH-20 | Data Custodians / Cloud and Database Operations | Secure technical handling and platform operation | Implement approved access, encryption, backup, retention, infrastructure, and operational controls | High | Operational reviews; access and incident workflows |
| SH-21 | Model Risk Management (MRM) / AI Governance | Controlled model development, validation, monitoring, and use | Define model governance; independently validate material models; approve model-risk conditions before use | High control influence | Model risk committee; model release gates |
| SH-22 | Internal Audit | Independent assurance over governance and controls | Independently assess design and operating effectiveness; retain audit independence | High assurance influence | Risk-based audit plan; evidence requests; audit reporting |
| SH-23 | Procurement / Vendor Management | Contractual, supplier, and third-party risk controls | Assess supplier risk, contractual controls, service dependencies, and exit arrangements | Medium–high | Procurement gates and supplier reviews |
| SH-24 | BI, Analytics, and Data Science Consumers | Accessible, documented, fit-for-purpose data | Define consumption needs; validate outputs; follow approved usage and data handling rules | Medium | Product discovery; UAT; user community |

## 3. Stakeholder analysis and engagement priorities

### Manage closely

Group Executive Sponsor, CDO, CIO, CRO, Chief Compliance Officer/MLRO, CISO, regional Privacy Officers, and principal business domain owners. They hold strategic, control, or material business decision rights.

### Keep actively involved

Data Platform Product Owner, Data Engineering Lead, domain Data Product Owners, Data Owners, Source System Owners, MRM, and Finance/Fraud/Credit leads. Their decisions directly affect implementation and operating effectiveness.

### Consult and enable

Data Stewards, Custodians, BI/Analytics/Data Science users, Procurement, and operational teams. They provide specialist requirements, operational feedback, or control execution.

### Independent assurance

Internal Audit must remain independent from design and day-to-day operation of controls it later audits. It may advise on auditability, but it does not become the control owner.

## 4. Minimum stakeholder onboarding information

Before a role is treated as formally assigned, record: named delegate; region and legal entity scope; delegated authority; decision limits; alternate; contact and escalation route; required training; and effective date. Role assignment alone does not prove that a person has legal or regulatory authority.

## 5. Open mobilization questions

1. Which executive is accountable for the overall investment and benefits realization?
2. Are domain owners assigned globally, regionally, or both?
3. Which legal entities and jurisdictions may originate, process, store, or consume each data class?
4. Which systems are business-critical and who owns their source data and change calendars?
5. Which roles require formal independence (e.g., model validation, compliance monitoring, internal audit)?
6. What delegated authority is required to approve access, data-definition changes, model releases, and risk exceptions?

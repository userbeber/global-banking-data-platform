# 2. Business context and problem landscape

## 2.1 Fictional organization profile

| Attribute | Planning assumption |
|---|---|
| Organization | Global Banking Group (fictional multinational bank) |
| Operating regions | Africa, Europe, North America, Asia-Pacific |
| Customers | 50 million target population |
| Accounts | 100 million target population |
| Daily transactions | 100 million per day as an architectural design target |
| Initial source landscape | Simulated core banking, payments, CRM, fraud/AML, lending, general ledger and reference-data systems |
| Data policy | Synthetic data only |
| Development environment | Windows 11 host, Ubuntu WSL2, Docker-based local services |
| Cloud direction | AWS-compatible architecture; no AWS account required for the local implementation |

These figures describe the fictional enterprise scenario, not measured production facts. The local implementation will execute bounded datasets sized for available hardware. Separate performance experiments may generate larger workloads incrementally and report the actual throughput, latency and resource use observed.

## 2.2 Operating complexity

The bank's data platform must account for several interacting dimensions:

- **Geography:** Country-specific legal entities, jurisdictions, time zones, data residency and operational calendars.
- **Currency:** Transaction currency, account currency, functional currency and reporting currency are different business concepts and must not be confused.
- **Time:** Event time, source update time, ingestion time, processing time and business-effective time can differ.
- **Identity:** A customer may have multiple identifiers across products, channels, countries and source applications. Identity links must carry confidence and provenance.
- **Business domains:** Customer, account, payment, fraud/AML, lending and finance records have different owners, definitions and lifecycle rules.
- **Processing patterns:** Some data is event-driven and time-sensitive; other data arrives in scheduled batches or controlled extracts.
- **Sensitivity:** Payment, identity, account, credit and investigation data require differentiated access and use restrictions.
- **Reconciliation:** Operational transaction records, payment clearing/settlement records and finance ledger entries are related but are not interchangeable.

## 2.3 Current-state problem hypotheses

Because this is a fictional case study, these are explicit design hypotheses to be tested by the simulated source systems and requirements analysis. They are not allegations about a real bank.

| ID | Problem hypothesis | Business consequence | Evidence the project should create |
|---|---|---|---|
| PH-01 | Payment events and customer context are spread across different systems and formats. | Analysts may lack a timely, consistent view of a payment and its parties. | Reconciled synthetic payment flow with source-to-target lineage. |
| PH-02 | Customer identifiers are not consistent across regions and applications. | Duplicate or fragmented customer views can distort decisions. | Identity-resolution rules, match confidence, exceptions and survivorship history. |
| PH-03 | Fraud indicators are evaluated in separate channels or with limited relationship context. | Suspicious patterns spanning accounts, devices, counterparties or corridors may be harder to identify. | Explainable rules/features and reproducible alert evidence. |
| PH-04 | Risk and lending datasets use inconsistent definitions and reporting cutoffs. | Portfolio exposure can be difficult to compare across entities. | Conformed lending facts, dimensions and as-of reporting rules. |
| PH-05 | Finance records and exchange-rate reference data require controlled reconciliation. | Consolidated totals may be difficult to explain or reproduce. | Reconciliation outcomes, rate provenance and exception handling. |
| PH-06 | Data definitions, quality rules and access decisions are not consistently discoverable. | Consumers may use data without understanding limitations or permitted use. | Catalog metadata, contracts, classification and policy evidence. |
| PH-07 | Pipeline failures and data delays may not be visible as business-impacting incidents. | Users may act on stale or incomplete outputs. | Pipeline/data observability, freshness checks, alerts and runbooks. |
| PH-08 | Platform growth can increase infrastructure and operating cost. | Uncontrolled resource use reduces sustainability. | Workload profiles, cost tagging, resource limits and optimization records. |

## 2.4 Target-state business capabilities

The target state is a set of business capabilities, not a commitment to one product or vendor:

1. **Payment event visibility:** Capture and correlate payment lifecycle events with stable identifiers and temporal context.
2. **Party and relationship context:** Link customer, account, counterparty and other approved reference information with provenance.
3. **Financial-crime analytics:** Produce explainable suspicious-activity indicators and investigation-ready evidence.
4. **Customer understanding:** Publish a governed customer view with identity confidence, source lineage and privacy boundaries.
5. **Credit portfolio insight:** Provide consistent facility, repayment, balance and risk-factor information for analytical consumption.
6. **Finance control and consolidation:** Support controlled currency conversion, accounting period logic and reconciliation.
7. **Data governance:** Make data meaning, ownership, classification, quality, retention and allowed use discoverable.
8. **Platform operations:** Monitor service health and data health, manage incidents and changes, and test recovery.

## 2.5 Value hypotheses

The proposed platform is expected to create value through the following mechanisms. No financial savings, fraud reduction or productivity improvement is claimed until a baseline and calculation method are defined.

| Value category | Value mechanism | Evidence required before claiming benefit |
|---|---|---|
| Loss prevention | Earlier identification and contextual investigation of potentially suspicious activity. | Comparable historical/synthetic baseline, alert quality and confirmed-case evaluation. |
| Analyst productivity | Less manual data gathering and improved consistency of case context. | Time-to-triage measurement and workflow comparison. |
| Customer experience | Better visibility of customer relationships and fewer avoidable data inconsistencies. | Customer-data quality and service process measures. |
| Credit risk | More complete and comparable portfolio information. | Reconciled exposure measures and model/risk governance evidence. |
| Finance efficiency | Reusable reconciliation logic and reproducible reporting datasets. | Close-cycle, reconciliation exception and rework measures. |
| Control effectiveness | Better lineage, access evidence, retention and data-quality monitoring. | Control tests, audit logs, exception closure and review records. |
| Technology sustainability | Shared capabilities, automation and right-sized compute. | Cost per workload, utilization and operational effort. |

## 2.6 Scope of the first coherent platform release

The first coherent release should prove one complete business path rather than attempt every advanced feature at once:

- Generate synthetic customer, account, payment, counterparty, FX-reference and risk-reference data.
- Ingest both batch files and payment events.
- Validate source contracts and record quality outcomes.
- Preserve immutable raw/bronze evidence and process governed silver data.
- Create gold-level payment monitoring and investigation datasets.
- Apply explainable fraud/AML demonstration rules and produce alerts with reason codes.
- Provide data freshness, quality, lineage and processing-run evidence.
- Expose controlled analytical outputs for review.
- Run locally using resource-bounded services, automated tests and reproducible deployment instructions.

The other three banking use cases will be represented in the shared model and subsequently implemented as coherent extensions. They should not be simulated as complete production solutions merely to inflate feature counts.

## 2.7 Out of scope for this portfolio simulation

- Processing real customer, account, cardholder or personal data.
- Connecting to an actual bank or payment network.
- Submitting real suspicious-activity reports or regulatory filings.
- Making autonomous real-world account freezes, payment rejections, credit decisions or customer actions.
- Claiming that a model or rule is approved for production financial-crime decisions.
- Claiming legal compliance, certification or regulatory approval.
- Claiming actual processing of 100 million transactions daily on the local machine.
- Deploying paid AWS resources as a prerequisite for completing the project.

## 2.8 Business narrative for an interview

"I designed the platform around a multinational bank's need to connect fragmented customer, account and payment data while preserving regional privacy, lineage and control. I prioritized the financial-crime use case because it forces the architecture to handle event timeliness, cross-domain context, explainability, quality and investigation evidence. I then designed the same governed foundation to support Customer 360, credit-risk analytics and financial consolidation. The platform is developed locally with synthetic data, and its AWS migration path is documented separately. I distinguish the bank's enterprise scale target from the workload actually measured on my development machine."

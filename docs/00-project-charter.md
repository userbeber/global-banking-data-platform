# Project Charter — Global Banking Group Enterprise Data Platform

## 1. Project purpose

Design, build, test, operate, and document a realistic enterprise data platform for a fictional multinational banking group. The platform will turn fragmented operational data into trusted, governed, secure, reusable data products for fraud and AML, customer intelligence, credit risk, and financial reporting.

## 2. Fictional organization

- **Organization:** Global Banking Group (fictional).
- **Operating regions:** Africa, Europe, North America, and Asia-Pacific.
- **Target customer population:** 50 million.
- **Target account population:** 100 million.
- **Architectural transaction target:** 100 million transactions per day.
- **Data policy:** use synthetic data only.

These figures define the design scenario. Local implementation volumes will be smaller and configurable.

## 3. Business outcomes

### 3.1 Cross-border payment fraud detection and AML — flagship

Provide traceable transaction processing and risk indicators that help authorized investigators identify suspicious activity, prioritize cases, and document decisions. The portfolio simulation will not make real-world accusations or automatically block real payments.

### 3.2 Global Customer 360

Create a governed customer view that resolves synthetic customer identities across source systems and links customers to accounts, transactions, products, and relationships.

### 3.3 Global credit risk management

Provide consistent loan, borrower, repayment, exposure, and credit-performance datasets for risk analysis.

### 3.4 Global financial consolidation

Provide reconciled multi-currency financial data, exchange-rate enrichment, and finance-ready reporting datasets.

## 4. Delivery constraints

- Build and run the standard development profile locally on Ubuntu WSL2.
- Do not require an AWS account or paid cloud services to complete the core project.
- Keep the default profile practical for a host with approximately 15 GB RAM.
- Use Docker Compose and staged service startup for the standard local profile.
- Keep Kubernetes optional.
- Provide AWS service mappings and separate future-deployment templates, clearly labelled as unexecuted until validated in an AWS account.
- Explain every executable code statement and configuration declaration with beginner-friendly comments wherever the file format supports comments.

## 5. Non-goals

- Processing real bank customer or payment data.
- Claiming the platform is certified against a regulation or security standard.
- Claiming actual AWS deployment without deployment evidence.
- Running 100 million transactions per day on the laptop.
- Replacing a bank's core banking, payment, fraud, or regulatory systems.

## 6. Engineering principles

1. **Business traceability:** connect each data product and technical control to a business outcome and KPI.
2. **Security by design:** least privilege, secret handling, encryption patterns, auditability, and data minimization.
3. **Data as a product:** define ownership, contracts, quality expectations, and service objectives.
4. **Reproducibility:** version code, infrastructure, configuration, and tests.
5. **Operability:** produce logs, metrics, alerts, runbooks, recovery procedures, and incident records.
6. **Cost awareness:** prefer local execution, bounded datasets, resource profiles, and explicit lifecycle management.
7. **Honest evidence:** distinguish design claims, local test results, and real cloud deployment evidence.

## 7. Success criteria

The project will be considered portfolio-ready when:

- The repository has a clear README, architecture diagrams, business documentation, and an understandable commit history.
- The four business use cases have documented stakeholders, KPIs, data products, requirements, and acceptance criteria.
- The flagship payment fraud/AML flow is executable end to end using synthetic data.
- Batch and streaming patterns are demonstrated and tested.
- Data contracts, schema evolution, data quality, lineage, security, and observability are implemented or evidenced through reproducible tests.
- CI/CD runs automated validation on pull requests.
- Backup and recovery and a disaster-recovery exercise have documented test results.
- The interview manual explains design trade-offs, failure modes, operational decisions, and measurable results.

## 8. Evidence expected in the GitHub portfolio

- Architecture and sequence diagrams.
- Architecture Decision Records (ADRs).
- Source-system assessment and data contracts.
- Python, SQL, Bash, and infrastructure code.
- Automated tests and CI workflows.
- Synthetic datasets and workload-generation configuration.
- Data quality and pipeline monitoring examples.
- Operational runbooks and recovery evidence.
- Screenshots or sanitized logs from reproducible local runs.
- A senior-level interview manual with technical trade-offs and example questions.

# Global Banking Group — Enterprise Data Platform

A production-style, AWS-compatible international banking data platform designed to run locally on Linux/Ubuntu WSL2 and to provide a documented migration path to AWS.

> **Project status:** Phase 0 — repository foundation and environment preflight. The application services and pipelines will be implemented in later phases.

## Business scenario

The fictional Global Banking Group operates across Africa, Europe, North America, and Asia-Pacific. It serves a target population of 50 million customers, manages 100 million accounts, and is designed around an architectural target of 100 million transactions per day.

All project data will be synthetic. No real customer, payment-card, account, or personal data will be used.

## Business capabilities

1. **Cross-border payment fraud detection and AML** — the flagship end-to-end use case.
2. **Global Customer 360** — a governed view of customers, relationships, accounts, and profitability.
3. **Global credit risk management** — lending exposure, portfolio quality, and risk indicators.
4. **Global financial consolidation** — multi-currency finance, reconciliation, and reporting.

## Local-first engineering approach

The project is developed and tested locally first. Open-source services will provide local implementations of the required platform capabilities. Separate architecture decisions and infrastructure templates will document how those capabilities map to AWS services.

A local S3-compatible object store is not Amazon S3, and local emulation is not proof of a successful AWS deployment. The repository will clearly distinguish local test evidence from cloud deployment evidence.

## Technology direction

The planned stack includes Python, SQL, Linux/Bash, Docker Compose, Apache Kafka, Apache Spark, Apache Airflow, dbt, Terraform, Git, GitHub Actions, and AWS-compatible architecture patterns. Specific component versions and resource limits will be pinned and validated in the implementation phases.

Kubernetes will be an optional advanced deployment track. It will not be required to run the standard laptop profile.

## Local hardware constraint

The default execution profile will be designed for a Windows 11 Pro host running Ubuntu on WSL2 with approximately 15 GB of RAM. The platform will use small, deterministic datasets by default and will start resource-intensive services in controlled groups rather than requiring every service to run at once.

The bank's 100-million-transactions-per-day figure is an architectural scale target. It is not a promise that the complete volume will be materialized on the development laptop. Scale tests will use configurable synthetic workloads and measured throughput.

## Repository roadmap

The full 33-stage implementation roadmap is in [`docs/roadmap/33-step-roadmap.md`](docs/roadmap/33-step-roadmap.md). The initial project charter is in [`docs/00-project-charter.md`](docs/00-project-charter.md).

## Start here

1. Open Ubuntu/WSL2.
2. Clone this repository after publishing it to your GitHub account.
3. Run `bash scripts/check_environment.sh`.
4. Review the results and install missing prerequisites using the Phase 0 environment guide.

The environment guide is [`docs/phase-00-environment.md`](docs/phase-00-environment.md).

## Security and compliance disclaimer

This is an educational portfolio simulation. It is not a bank production system, legal opinion, regulatory compliance certification, or substitute for a bank's formal security and compliance review. Regulatory frameworks will be translated into demonstrable engineering controls and documented assumptions.

## License

A repository license will be selected before public release. Do not represent this project as proprietary work for a real bank.

# Stage 9 — Define the Enterprise Architecture

## Purpose

This stage defines the target-state enterprise architecture for the fictional Global Banking Group. It translates the business goals, KPIs, stakeholders, data products, requirements, service objectives and assessed sources from Stages 1–8 into one coherent architecture.

## Architecture scope

The architecture covers eight views:

1. Data architecture.
2. Application and integration architecture.
3. AWS cloud architecture.
4. Security architecture.
5. Network architecture.
6. Analytics and BI architecture.
7. Machine learning and AI architecture.
8. Disaster recovery architecture.

It also defines system boundaries, environments, trust boundaries, technology decisions, architecture trade-offs and validation evidence.

## Important implementation boundary

The project is local-first and must run without an AWS account. The repository will implement a laptop-sized profile using Docker Compose and open-source services. AWS architecture and Terraform templates will be documented as deployment-ready reference designs, but no real AWS deployment or AWS service behavior will be claimed until it is actually provisioned and tested.

The simulated bank's enterprise scale (50 million customers, 100 million accounts and an architectural target of 100 million transactions per day) is a design and load-model target. Local execution uses configurable, smaller synthetic datasets. A local benchmark is not evidence of production-scale throughput or availability.

## Install

See the installation commands in this file's delivery message. The package root is `global-banking-data-platform-stage-09/`.

## Documents

- `docs/architecture/01-enterprise-architecture-vision-and-principles.md`
- `docs/architecture/02-system-context-and-architecture-boundaries.md`
- `docs/architecture/03-target-state-enterprise-architecture.md`
- `docs/architecture/04-data-architecture.md`
- `docs/architecture/05-application-and-integration-architecture.md`
- `docs/architecture/06-aws-cloud-and-account-architecture.md`
- `docs/architecture/07-security-architecture.md`
- `docs/architecture/08-network-architecture.md`
- `docs/architecture/09-analytics-and-bi-architecture.md`
- `docs/architecture/10-ml-ai-architecture.md`
- `docs/architecture/11-disaster-recovery-architecture.md`
- `docs/architecture/12-environment-and-deployment-topology.md`
- `docs/architecture/13-data-flow-and-trust-boundaries.md`
- `docs/architecture/14-technology-selection-and-tradeoffs.md`
- `docs/architecture/15-architecture-quality-attributes-and-validation.md`
- `docs/adr/0010-enterprise-target-architecture.md`
- `docs/roadmap/stage-09-acceptance-criteria.md`

## Architecture status vocabulary

- **Target:** intended enterprise architecture.
- **Local implemented:** runnable and verified on the developer workstation.
- **Reference:** documented AWS design not yet provisioned.
- **Optional:** advanced extension not required for the laptop-sized baseline.
- **Assumption:** fictional input requiring validation in a real bank.

A component must not be labelled implemented merely because it appears in a diagram or Terraform file.

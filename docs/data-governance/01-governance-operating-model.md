# 01 — Governance Operating Model

## Objective

Establish decision rights and repeatable controls across the data lifecycle without creating a central bottleneck for every domain decision.

## Federated model

The central Data Governance Council sets policy, common definitions, control standards and escalation rules. Domain data owners are accountable for domain-level decisions. Data stewards maintain definitions, metadata and quality rules. Data product owners are accountable for consumer outcomes and product SLOs. Platform engineering implements reusable enforcement capabilities. Information Security, Privacy, Risk, Compliance and Legal perform independent review within their mandates.

## Governance forums

| Forum | Purpose | Typical cadence | Decision output |
|---|---|---|---|
| Enterprise Data Governance Council | Policy, standards, cross-domain disputes | Monthly | Approved standards, exceptions, owners |
| Domain Data Council | Definitions, quality, access and remediation | Biweekly | Domain decisions and action log |
| Data Product Review | Product health, consumer feedback and SLOs | Monthly | Product backlog and risk actions |
| Security and Privacy Review | Threats, access, purpose, retention and incidents | At design and material change | Risk assessment and control actions |
| FinOps Review | Spend, anomalies and unit cost | Monthly | Budget actions and optimization decisions |

Cadence is a proposed operating design and should be adjusted to risk and organizational practice.

## Required governance artifacts

Every data asset and product must have an owner, steward, business description, technical schema, classification, permitted purposes, retention rule, lineage, quality rules, access policy, operational owner and cost attribution.

## Exception management

Exceptions require a documented rationale, risk assessment, compensating controls, approving authority, expiry date and remediation owner. No exception can override applicable law or binding regulatory requirements.

## Decision principle

Policy is centrally consistent; execution and remediation are owned as close as practical to the data domain and product.

# 02 — Roles, Accountability and Decision Rights

## Role definitions

- **Data domain owner:** accountable for domain meaning, permitted use, quality risk acceptance and access approval.
- **Data steward:** maintains glossary terms, metadata, reference values, quality rules and issue triage.
- **Data product owner:** accountable for product scope, consumers, product contract, roadmap and product SLO.
- **Source system owner:** accountable for source semantics, change notification, extraction authorization and source-side remediation.
- **Platform owner:** accountable for shared infrastructure, reliability, security integration and platform cost controls.
- **Security owner:** defines security standards, threat controls, identity and monitoring requirements.
- **Privacy lead / DPO-equivalent role:** advises on privacy obligations, purpose, minimization, rights and impact assessments according to jurisdiction and organizational mandate.
- **Risk and compliance:** define applicable control obligations and independently challenge control design.
- **FinOps owner:** maintains cost allocation, budgets, forecasts and optimization governance.

## Decision-right rules

1. Data owners approve business definitions, classification and domain-level access.
2. Product owners define consumer-facing product requirements and quality expectations within approved policy.
3. Security approves security architecture and exceptions within its mandate.
4. Privacy/legal/compliance determine applicable obligations; engineering must not infer legal basis.
5. Platform engineering selects implementation patterns inside approved architecture guardrails.
6. A producer cannot unilaterally redefine a shared event contract; follow Stage 12 change governance.
7. Conflicts spanning domains escalate to the Data Governance Council.

## RACI discipline

One role should be clearly accountable for each decision. Multiple teams may be responsible for execution, but accountability must not be ambiguous. The CSV ownership register is a role-based proposal, not evidence that named individuals have accepted assignments.

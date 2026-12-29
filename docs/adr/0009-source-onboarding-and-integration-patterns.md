# ADR-0009 — Source Onboarding and Integration Patterns

- **Status:** Proposed
- **Date:** 2026-12-29
- **Decision owners:** Enterprise Data Architect, Domain Data Owners, Platform Engineering, Security and Privacy representatives

## Context

The fictional global bank has heterogeneous sources: transactional databases, payment events, CRM APIs, financial-crime case systems, lending applications, finance extracts and external/reference services. They differ in latency, sensitivity, change semantics and operational criticality.

## Decision

Adopt an evidence-led, source-specific integration strategy:

- CDC or transactional outbox for approved change capture from operational systems where supported.
- Event streaming for payment, fraud and approved AML lifecycle signals.
- Controlled REST APIs for bounded CRM, reference and FX retrieval.
- Immutable, manifest-driven batch extracts for finance and scheduled reference data.
- Periodic snapshots/control totals to reconcile incremental ingestion.
- Explicit source onboarding gates, classification and named ownership.

## Rationale

No single ingestion pattern is appropriate for every source. The strategy balances latency, source protection, auditability, sensitivity and recoverability. It also prevents the common mistake of assuming that Kafka, CDC or APIs are automatically available from every bank system.

## Consequences

- Each source needs a documented interface contract and operational runbook.
- Pipeline semantics must be idempotent and support replay where permitted.
- Source-specific controls increase implementation work but reduce ambiguity and operational risk.
- The local portfolio will simulate source behaviours; a real AWS integration requires actual credentials, network access, approvals and service configuration.

## Rejected alternatives

- One universal batch pattern: insufficient for low-latency payment/fraud use cases.
- One universal streaming pattern: unnecessary and potentially harmful for controlled finance close extracts and slow-changing reference data.
- Direct production database reads from analytics: rejected unless specifically approved and isolated from operational workload.

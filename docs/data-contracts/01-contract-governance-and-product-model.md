# 01 — Contract governance and data-product model

## Definition

A data contract is a versioned agreement between a producer and its consumers. It describes more than field names: it includes meaning, grain, ownership, delivery expectations, quality rules, security classification, retention, compatibility and change procedures.

## Contract layers

1. **Technical schema:** serialization shape, types, required fields and constraints.
2. **Semantic contract:** business definitions, units, currency meaning, event-time meaning and identity semantics.
3. **Operational contract:** delivery cadence, freshness, availability, replay and support expectations.
4. **Governance contract:** owner, steward, classification, permitted use, retention and approval.

A schema can be syntactically valid while the data contract is semantically wrong. For example, using a decimal floating-point field for a money amount without a currency and unit definition is insufficient.

## Accountabilities

- Producer Data Product Owner: accountable for meaning, quality and consumer communication.
- Producer Engineering Owner: responsible for implementation, schema publication and compatibility tests.
- Data Governance: approves enterprise definitions and classification.
- Consumer Owner: confirms fitness for the intended use and registers dependencies.
- Platform Team: operates registry, validation and audit capabilities.

## Required release gate

No production producer may publish a new major contract version without an owner, schema review, compatibility result, sample payload, consumer-impact assessment, migration plan and rollback/deprecation plan.

# 14 — Model Governance and Schema Change

## Ownership

Each model has a business owner, technical owner, steward, consumers and classification. Shared canonical changes require domain review and platform compatibility assessment.

## Change categories

- **Backward-compatible:** add nullable/optional field, add a non-breaking reference value, or introduce a new product view.
- **Conditionally compatible:** change semantics, widen a domain or add a required field with a staged migration.
- **Breaking:** rename/remove field, change meaning, change key or grain, or alter units/currency semantics.

## Change process

1. Raise a versioned change proposal with business reason.
2. Identify affected contracts, pipelines, BI/ML consumers and regulatory outputs.
3. Assess privacy, retention, quality and performance impact.
4. Obtain domain owner and technical governance approval.
5. Publish migration, compatibility window and deprecation date.
6. Test backfill/replay and reconciliation.
7. Deploy using expand-migrate-contract where feasible.
8. Monitor and retain rollback evidence.

## Schema registry and contracts

Event schema compatibility must be configured explicitly (for example, backward compatibility for selected topics). Compatibility settings must match consumer deployment strategy and cannot replace semantic review.

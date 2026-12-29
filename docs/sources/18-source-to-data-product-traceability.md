# 18 — Source-to-Data-Product Traceability

| Source | Customer 360 DP-001 | Payment Intelligence DP-002 | Fraud DP-003 | AML DP-004 | Credit Risk DP-005 | Finance DP-006 | Regulatory DP-007 |
|---|---|---|---|---|---|---|---|
| Core Banking SRC-01 | Primary | Supporting | Supporting | Supporting | Supporting | Primary posting/balance input | Supporting |
| Payments SRC-02 | — | Primary | Primary signal | Primary signal | — | Settlement/fee input | Payment reporting input |
| CRM SRC-03 | Primary | — | Approved attributes only | Approved attributes only | Borrower attributes | — | Approved attributes |
| Fraud SRC-04 | — | Feedback | Primary | Approved signals | — | — | Approved aggregate evidence |
| AML SRC-05 | — | — | Approved signals only | Primary | — | — | Restricted approved outputs only |
| Lending SRC-06 | Relationship summary | — | — | Approved signals only | Primary | Exposure input | Credit reporting input |
| Finance SRC-07 | — | — | — | — | Reconciliation input | Primary | Primary financial source |
| FX SRC-08 | — | — | — | — | FX exposure support | Primary conversion input | Reporting conversion support |
| Reference SRC-09 | Country/currency context | Payment code/calendar | Rule dimensions | Jurisdiction/rule dimensions | Risk classification | Entity/period/COA mapping | Regulatory code mapping |

## Traceability rules

- A source-to-product relationship must state whether it is primary, supporting, restricted or prohibited.
- Do not propagate sensitive source fields merely because a downstream product consumes some attributes.
- Record field-level lineage and transformation rules during implementation.
- A product owner approves the consumed field set; a source owner approves its extraction; governance approves shared definitions.
- All product outputs must retain sufficient source provenance for reconciliation and investigation.

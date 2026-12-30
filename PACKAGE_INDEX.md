# Stage 12 package index

| Path | Purpose |
|---|---|
| `docs/data-contracts/` | Governance, schema lifecycle, compatibility and operating model |
| `schemas/json/payment-event-v1.schema.json` | Initial payment event schema |
| `schemas/json/payment-event-v2.schema.json` | Compatible additive payment event schema |
| `schemas/json/payment-event-v2-breaking-example.schema.json` | Deliberately incompatible example for teaching and tests |
| `data/contracts/examples/` | Synthetic valid and invalid contract payloads |
| `scripts/validate_data_contracts.py` | Standard-library contract and compatibility validator |
| `tests/test_data_contracts.py` | Automated unit tests |
| `docs/adr/0013-data-contract-and-schema-evolution-policy.md` | Architecture decision record |
| `docs/roadmap/stage-12-acceptance-criteria.md` | Stage acceptance criteria |

Generated test output is not required to be committed. No real customer data is included.

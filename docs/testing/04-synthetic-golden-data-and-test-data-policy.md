# 04 — Synthetic Golden Data and Test Data Policy

## Approved test data

The Stage 19 golden dataset consists only of artificial payment events with identifiers prefixed `GBG-TST-`. Timestamps are fixed to make the fixture deterministic. The expected Gold result is documented separately and is compared using exact integer minor-unit totals; no floating-point currency arithmetic is used.

## Rules

- Never copy live customer, account, card, identity, payment or ledger data into this repository.
- Synthetic data should preserve relevant edge cases without copying real-world personal attributes.
- Golden records are deliberately small, version-controlled, deterministic and reviewed with their expected output.
- A test must not depend on the order of input records unless order is part of the contract.
- Credentials in security tests must be dummy marker strings created in temporary directories.
- Any production-derived or masked data would require a separate documented approval and controlled access process; it is not included in this package.

## Golden fixture update

Changing an expected output requires a review that explains the business rule change, the old and new expected totals, affected contracts and downstream products. Do not update expected values merely to make a failing test pass.

# Stage 12 acceptance criteria

- [ ] Contract governance and accountable roles are documented.
- [ ] Payment event v1 and v2 are stored as versioned JSON Schemas.
- [ ] A valid synthetic event passes each matching schema.
- [ ] Invalid amount, currency and missing event ID examples are rejected.
- [ ] The additive v1-to-v2 change passes the documented compatibility checker.
- [ ] A deliberately breaking schema change is rejected by the compatibility checker.
- [ ] Unit tests pass using Python's standard library.
- [ ] CI gate commands are documented.
- [ ] Schema registry target/local implementation boundary is explicit.
- [ ] No real customer or payment data is included.

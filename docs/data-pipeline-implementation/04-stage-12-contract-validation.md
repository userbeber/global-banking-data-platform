# 04 — Stage 12 Contract Validation

The Stage 12 `payment-event-v1.schema.json` remains the source of truth. The implementation validates producer payloads before publishing and validates consumed messages again before Bronze acceptance.

## Validation outcomes

- Valid message: accepted for Bronze.
- Invalid JSON: stored in Quarantine with decoding error.
- JSON Schema violation: stored in Quarantine with validation details.
- Storage failure: do not commit the source offset.

The implementation uses `jsonschema` and a validator selected from the `$schema` declaration. It does not replace the schema with a duplicate inline definition.

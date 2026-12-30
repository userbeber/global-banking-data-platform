# 13 — Local implementation and runbook

## Implemented locally

- Payment event schemas v1 and v2 in JSON Schema files.
- Valid and invalid synthetic event examples.
- Python standard-library validator for the subset used in the examples.
- Conservative structural compatibility checker.
- Unit tests covering valid payloads, invalid payloads, additive evolution and a breaking change.

## Run

```bash
# Run the contract demonstration.
python scripts/validate_data_contracts.py

# Run the automated unit tests.
python -m unittest discover -s tests -p 'test_data_contracts.py' -v
```

## Limitations

The validator does not implement the complete JSON Schema specification: references, combinators, conditional schemas, unevaluated properties, content encoding and many format behaviors are not implemented. The compatibility checker does not model every registry-specific reader/writer rule. Use a standards-compliant validator and registry compatibility API for production.

## Incident response

If a producer payload fails validation: quarantine it with restricted access, emit a redacted diagnostic containing producer/contract/version/event ID/rule ID, alert the producer owner, preserve replay capability, correct the producer or contract through change control, and replay only after validation. Never silently coerce a financial amount or discard a rejected payment event.

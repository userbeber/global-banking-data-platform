# Stage 12 — Define Data Contracts, Schemas and Schema Evolution

## Purpose

This stage establishes machine-readable data contracts and a repeatable contract-validation workflow for the Global Banking Group platform. It covers event schemas, contract ownership, compatibility, producer/consumer obligations, schema evolution, testing and controlled deprecation.

## Scope

- Define the shared payment-event contract as an executable JSON Schema.
- Demonstrate a compatible additive schema change from v1 to v2.
- Validate good and bad synthetic events with Python's standard library only.
- Check the structural compatibility rules documented for this project.
- Add tests suitable for local execution and a CI quality gate.
- Map the local approach to a managed schema registry in the AWS target architecture.

## Important boundary

The local implementation is a deliberately limited JSON Schema validator for the subset used by these examples. It is not a complete JSON Schema implementation and is not a production schema registry. The compatibility checker is an explicit project policy checker, not a substitute for a registry vendor's compatibility engine. The AWS registry is a target architecture component, not deployed by this local proof of concept.

## Prerequisites

- Python 3.14 or a compatible Python 3 version.
- The repository virtual environment is recommended, but this stage uses only the Python standard library.

## Run the contract checks

```bash
# Navigate to the repository root.
cd ~/projects/global-banking-data-platform

# Run the executable contract and compatibility checks.
python scripts/validate_data_contracts.py

# Run the unit tests using Python's standard library.
python -m unittest discover -s tests -p 'test_data_contracts.py' -v
```

## Expected result

The valid v1 and v2 examples pass; deliberately invalid examples are rejected; the additive v1-to-v2 change passes the project's documented compatibility policy; and the unit-test suite passes.

## Files

- `schemas/json/`: versioned event schemas.
- `data/contracts/examples/`: synthetic valid and invalid event payloads.
- `scripts/`: executable validation and compatibility checks.
- `tests/`: automated unit tests.
- `docs/data-contracts/`: governance, design and operating documentation.

## Security

All payloads are synthetic. Do not place personal, payment-card, authentication or real customer data in examples. Contract validation does not replace authentication, authorization, encryption, tokenization or privacy controls.

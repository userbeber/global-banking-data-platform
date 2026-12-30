"""Validate payment events against the versioned Stage 12 JSON Schema."""

# Import the JSON and filesystem modules.
import json
from pathlib import Path
from typing import Any

# Import the standards-based JSON Schema validator.
from jsonschema.validators import validator_for


# Load and check the schema document once per caller.
def load_validator(schema_path: Path):
    # Read the committed Stage 12 schema.
    with schema_path.open("r", encoding="utf-8") as source:
        schema = json.load(source)

    # Select the validator matching the schema's declared draft.
    validator_class = validator_for(schema)

    # Verify that the schema itself is valid.
    validator_class.check_schema(schema)

    # Return a validator instance for repeated event checks.
    return validator_class(schema)


# Return validation errors as concise stable strings.
def validation_errors(payload: Any, schema_path: Path) -> list[str]:
    # Build the validator from the Stage 12 schema.
    validator = load_validator(schema_path)

    # Collect all errors and sort them by the failing instance path.
    errors = sorted(
        validator.iter_errors(payload),
        key=lambda error: tuple(str(part) for part in error.absolute_path),
    )

    # Format each error without dumping the full source payload.
    return [
        f"{'.'.join(str(part) for part in error.absolute_path) or '$'}: {error.message}"
        for error in errors
    ]


# Validate an event and raise a clear exception when it violates the contract.
def validate_payment_event(payload: Any, schema_path: Path) -> None:
    # Calculate the contract validation errors.
    errors = validation_errors(payload, schema_path)

    # Stop when one or more validation errors exist.
    if errors:
        raise ValueError("Payment event violates Stage 12 schema: " + "; ".join(errors))

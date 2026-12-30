#!/usr/bin/env python3
"""Validate the local payment-event contract examples and schema evolution."""

# Import the command-line argument parser.
import argparse
# Import the date-time parser used for RFC 3339 validation.
from datetime import datetime
# Import JSON support for schemas and event payloads.
import json
# Import regular-expression support for simple schema patterns.
import re
# Import the system module for process exit codes.
import sys
# Import paths for locating repository files.
from pathlib import Path

# Resolve the repository root from this script's location.
ROOT = Path(__file__).resolve().parents[1]
# Define the directory containing JSON Schemas.
SCHEMA_DIR = ROOT / "schemas" / "json"
# Define the directory containing synthetic contract examples.
EXAMPLE_DIR = ROOT / "data" / "contracts" / "examples"

# Load a JSON document from the supplied path.
def load_json(path):
    # Open the document as UTF-8 text.
    with path.open(encoding="utf-8") as handle:
        # Parse and return the JSON value.
        return json.load(handle)

# Return whether a Python value matches a JSON Schema primitive type.
def matches_type(value, expected):
    # Match JSON objects to Python dictionaries.
    if expected == "object":
        return isinstance(value, dict)
    # Match JSON arrays to Python lists.
    if expected == "array":
        return isinstance(value, list)
    # Match JSON strings to Python strings.
    if expected == "string":
        return isinstance(value, str)
    # Match JSON integers while excluding Python booleans.
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    # Match JSON numbers while excluding Python booleans.
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    # Match JSON booleans to Python booleans.
    if expected == "boolean":
        return isinstance(value, bool)
    # Match JSON null to Python None.
    if expected == "null":
        return value is None
    # Reject schema types not supported by this local subset validator.
    raise ValueError(f"Unsupported schema type: {expected}")

# Validate a payload against the subset of JSON Schema used by this project.
def validate_instance(payload, schema, location="$", errors=None):
    # Create the shared error list for recursive validation.
    if errors is None:
        errors = []
    # Check the declared JSON Schema type.
    expected_type = schema.get("type")
    # Record a type mismatch and stop descending into the wrong shape.
    if expected_type and not matches_type(payload, expected_type):
        errors.append(f"{location}: expected {expected_type}")
        return errors
    # Apply object-specific constraints only to dictionaries.
    if isinstance(payload, dict):
        # Find required properties absent from the payload.
        for field in schema.get("required", []):
            # Record each missing required property.
            if field not in payload:
                errors.append(f"{location}.{field}: required property is missing")
        # Read the property definitions from the schema.
        properties = schema.get("properties", {})
        # Validate every property that has a schema definition.
        for field, value in payload.items():
            # Resolve the child schema for the current property.
            child_schema = properties.get(field)
            # Reject undeclared fields when additional properties are disabled.
            if child_schema is None and schema.get("additionalProperties") is False:
                errors.append(f"{location}.{field}: additional property is not allowed")
                continue
            # Skip fields allowed by the additional-properties policy.
            if child_schema is None:
                continue
            # Validate the child value recursively.
            validate_instance(value, child_schema, f"{location}.{field}", errors)
    # Apply string-specific constraints only to strings.
    if isinstance(payload, str):
        # Check the minimum string length.
        if len(payload) < schema.get("minLength", 0):
            errors.append(f"{location}: string is shorter than minLength")
        # Check a declared regular-expression pattern.
        if "pattern" in schema and re.fullmatch(schema["pattern"], payload) is None:
            errors.append(f"{location}: string does not match required pattern")
        # Validate the date-time format used by the payment contract.
        if schema.get("format") == "date-time":
            # Convert the trailing Z to an explicit UTC offset for parsing.
            normalized = payload[:-1] + "+00:00" if payload.endswith("Z") else payload
            # Attempt to parse the timestamp.
            try:
                # Parse the timestamp using Python's ISO date-time parser.
                parsed = datetime.fromisoformat(normalized)
                # Require a timezone-aware timestamp.
                if parsed.tzinfo is None:
                    errors.append(f"{location}: date-time must include a timezone")
            # Record malformed date-time values.
            except ValueError:
                errors.append(f"{location}: invalid date-time value")
    # Apply numeric lower-bound constraints to integers and numbers.
    if isinstance(payload, (int, float)) and not isinstance(payload, bool):
        # Enforce the declared minimum value.
        if "minimum" in schema and payload < schema["minimum"]:
            errors.append(f"{location}: value is below minimum")
    # Enforce any declared enum values.
    if "enum" in schema and payload not in schema["enum"]:
        errors.append(f"{location}: value is not in the allowed enum")
    # Return all validation errors collected for the payload.
    return errors

# Check the project's conservative structural compatibility policy.
def compatibility_issues(old_schema, new_schema):
    # Start with an empty list of compatibility findings.
    issues = []
    # Compare the root-level schema types.
    if old_schema.get("type") != new_schema.get("type"):
        issues.append("Root type changed")
    # Read old and new property definitions.
    old_props = old_schema.get("properties", {})
    new_props = new_schema.get("properties", {})
    # Find newly required fields that old producers did not have to provide.
    added_required = set(new_schema.get("required", [])) - set(old_schema.get("required", []))
    # Flag newly required fields as incompatible.
    for field in sorted(added_required):
        issues.append(f"New required field is incompatible: {field}")
    # Compare properties that existed in the old schema.
    for field, old_definition in old_props.items():
        # Resolve the corresponding property in the new schema.
        new_definition = new_props.get(field)
        # Flag removed properties as incompatible under this policy.
        if new_definition is None:
            issues.append(f"Property was removed: {field}")
            continue
        # Reject a changed primitive type.
        if old_definition.get("type") != new_definition.get("type"):
            issues.append(f"Property type changed: {field}")
        # Reject narrowing an existing enum's allowed values.
        old_enum = set(old_definition.get("enum", []))
        new_enum = set(new_definition.get("enum", []))
        if old_enum and not old_enum.issubset(new_enum):
            issues.append(f"Existing enum values were removed: {field}")
        # Reject a stricter minimum that excludes old valid values.
        old_min = old_definition.get("minimum")
        new_min = new_definition.get("minimum")
        if old_min is not None and new_min is not None and new_min > old_min:
            issues.append(f"Minimum constraint was narrowed: {field}")
        # Reject a stricter minimum string length that excludes old values.
        old_length = old_definition.get("minLength", 0)
        new_length = new_definition.get("minLength", 0)
        if new_length > old_length:
            issues.append(f"Minimum string length was narrowed: {field}")
    # Return all compatibility findings.
    return issues

# Validate examples and schema evolution when invoked from the command line.
def main():
    # Create the command-line parser.
    parser = argparse.ArgumentParser(description="Validate local payment data contracts.")
    # Add an optional flag to print detailed validation results.
    parser.add_argument("--quiet", action="store_true", help="Print only the final result.")
    # Parse command-line arguments.
    args = parser.parse_args()
    # Load the v1 and v2 schemas.
    schema_v1 = load_json(SCHEMA_DIR / "payment-event-v1.schema.json")
    schema_v2 = load_json(SCHEMA_DIR / "payment-event-v2.schema.json")
    # Load valid and deliberately invalid event examples.
    valid_v1 = load_json(EXAMPLE_DIR / "payment-event-v1-valid.json")
    valid_v2 = load_json(EXAMPLE_DIR / "payment-event-v2-valid.json")
    invalid_files = [
        "payment-event-invalid-negative-amount.json",
        "payment-event-invalid-currency.json",
        "payment-event-invalid-missing-event-id.json",
    ]
    # Validate the v1 example against the v1 schema.
    v1_errors = validate_instance(valid_v1, schema_v1)
    # Validate the v2 example against the v2 schema.
    v2_errors = validate_instance(valid_v2, schema_v2)
    # Check that each deliberately invalid example is rejected.
    invalid_results = []
    # Iterate over all negative fixtures.
    for filename in invalid_files:
        # Load the current negative example.
        payload = load_json(EXAMPLE_DIR / filename)
        # Validate it against v1 and retain the resulting errors.
        errors = validate_instance(payload, schema_v1)
        # Record whether the invalid payload was correctly rejected.
        invalid_results.append((filename, bool(errors), errors))
    # Evaluate the additive compatibility change from v1 to v2.
    compatible_issues = compatibility_issues(schema_v1, schema_v2)
    # Evaluate a deliberately breaking v2 schema example.
    breaking_schema = load_json(SCHEMA_DIR / "payment-event-v2-breaking-example.schema.json")
    breaking_issues = compatibility_issues(schema_v1, breaking_schema)
    # Determine whether every required validation behaved as expected.
    passed = not v1_errors and not v2_errors and all(item[1] for item in invalid_results) and not compatible_issues and bool(breaking_issues)
    # Print detailed results unless quiet mode was requested.
    if not args.quiet:
        # Report v1 validation.
        print(f"Valid v1 event: {'PASS' if not v1_errors else 'FAIL'}")
        # Report v2 validation.
        print(f"Valid v2 event: {'PASS' if not v2_errors else 'FAIL'}")
        # Report all negative fixtures.
        for filename, rejected, errors in invalid_results:
            print(f"Invalid fixture rejected ({filename}): {'PASS' if rejected else 'FAIL'}")
            for error in errors:
                print(f"  - {error}")
        # Report compatible additive evolution.
        print(f"v1 -> v2 additive compatibility: {'PASS' if not compatible_issues else 'FAIL'}")
        # Report the breaking schema detection.
        print(f"Breaking schema detected: {'PASS' if breaking_issues else 'FAIL'}")
        # Show compatibility findings for the intentionally breaking example.
        for issue in breaking_issues:
            print(f"  - {issue}")
    # Print the overall result.
    print("STAGE 12 DATA CONTRACT VALIDATION: PASS" if passed else "STAGE 12 DATA CONTRACT VALIDATION: FAIL")
    # Return a process status suitable for CI.
    return 0 if passed else 1

# Execute the command-line entry point only when this file is run directly.
if __name__ == "__main__":
    # Exit with the validation result so CI can fail on contract violations.
    sys.exit(main())

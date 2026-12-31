#!/usr/bin/env python3
"""Validate a Stage 21 deployment manifest against the deployment policy."""

# Import standard-library path and JSON helpers.
import argparse
import json
from pathlib import Path
import sys

# Add the repository's src directory so this script works without package installation.
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

# Import the reusable deployment manifest validator.
from global_banking_deployment.manifest import validate_deployment_manifest


def main() -> int:
    # Parse the deployment manifest path from the command line.
    parser = argparse.ArgumentParser(description="Validate deployment manifest evidence.")
    parser.add_argument("manifest", type=Path, help="Path to the completed deployment JSON file")
    args = parser.parse_args()

    # Load the JSON file without printing any manifest values.
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print("ERROR: Deployment manifest file was not found.", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: Deployment manifest is not valid JSON: {exc}", file=sys.stderr)
        return 2

    # Run the deployment policy checks.
    errors = validate_deployment_manifest(manifest)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print("STAGE 21 DEPLOYMENT MANIFEST: FAIL")
        return 1

    # Report success without echoing evidence values.
    print("STAGE 21 DEPLOYMENT MANIFEST: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

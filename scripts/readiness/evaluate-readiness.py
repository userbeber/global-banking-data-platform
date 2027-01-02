#!/usr/bin/env python3
"""Evaluate a supplied Stage 23 readiness evidence JSON document offline."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_readiness.policy import evaluate_readiness  # noqa: E402


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SystemExit(f"ERROR: JSON file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise SystemExit(f"ERROR: Invalid JSON in {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise SystemExit(f"ERROR: Expected a JSON object in {path}")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", required=True, type=Path, help="Readiness evidence JSON file")
    parser.add_argument(
        "--policy",
        type=Path,
        default=ROOT / "config/data-readiness/readiness-policy.json",
        help="Readiness policy JSON file",
    )
    args = parser.parse_args()

    try:
        decision = evaluate_readiness(load_json(args.policy), load_json(args.evidence))
    except (ValueError, TypeError) as exc:
        print(json.dumps({"decision": "INVALID_EVIDENCE", "error": str(exc)}, sort_keys=True))
        return 2

    print(json.dumps(decision, indent=2, sort_keys=True))
    return 0 if decision["decision"] == "READY_FOR_REVIEW" else 2


if __name__ == "__main__":
    raise SystemExit(main())

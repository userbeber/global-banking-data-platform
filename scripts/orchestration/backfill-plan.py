#!/usr/bin/env python3
"""Validate a requested history window and emit a planning-only backfill record."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_orchestration.policy import validate_backfill_window  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-date", required=True, help="inclusive ISO date YYYY-MM-DD")
    parser.add_argument("--end-date", required=True, help="inclusive ISO date YYYY-MM-DD")
    args = parser.parse_args()
    try:
        plan = validate_backfill_window(args.start_date, args.end_date)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(plan, indent=2, sort_keys=True))
    print("PASS: Backfill request validated for planning only; no DAG was triggered.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

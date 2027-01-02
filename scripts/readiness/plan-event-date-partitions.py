#!/usr/bin/env python3
"""Offline UTC event-date partition planner for Stage 23.3."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_readiness.partition_selection import (  # noqa: E402
    build_event_date_partition_plan,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--start-utc",
        required=True,
        help="Inclusive UTC start, e.g. 2027-01-01T22:30:00Z",
    )
    parser.add_argument(
        "--end-utc",
        required=True,
        help="Exclusive UTC end, e.g. 2027-01-03T02:15:00Z",
    )
    args = parser.parse_args()

    try:
        result = build_event_date_partition_plan(
            start_utc=args.start_utc,
            end_utc=args.end_utc,
        )
    except (TypeError, ValueError, OverflowError) as exc:
        print(json.dumps({
            "decision": "BLOCKED",
            "execution_authorized": False,
            "execution_enabled": False,
            "error": str(exc),
            "side_effects": {
                "kafka_records_consumed": 0,
                "kafka_offsets_modified": False,
                "objects_published": 0,
                "pipeline_executed": False,
            },
        }, indent=2, sort_keys=True), file=sys.stderr)
        return 2

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Build a Stage 23.4 dry-run record using supplied JSON evidence only."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import jsonschema

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from global_banking_readiness.dry_run import build_dry_run_record  # noqa: E402


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"JSON file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path}: {exc}") from exc

    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "--readiness-evidence",
        required=True,
        type=Path,
        help="Supplied Stage 23 readiness evidence JSON",
    )
    parser.add_argument(
        "--kafka-candidate-plan",
        required=True,
        type=Path,
        help="Supplied read-only Kafka candidate-plan JSON",
    )
    parser.add_argument(
        "--partition-plan",
        required=True,
        type=Path,
        help="Supplied UTC event-date partition-plan JSON",
    )
    parser.add_argument(
        "--policy",
        type=Path,
        default=ROOT / "config/data-readiness/readiness-policy-stage23-synthetic.json",
        help="Stage 23 synthetic readiness policy",
    )
    parser.add_argument(
        "--environment",
        type=Path,
        default=ROOT / "config/data-readiness/environments/local.json",
        help="Local environment safety profile",
    )
    parser.add_argument(
        "--kafka-config",
        type=Path,
        default=ROOT / "config/data-readiness/stage23-kafka.json",
        help="Dedicated Stage 23 Kafka configuration",
    )
    parser.add_argument(
        "--generated-at-utc",
        required=True,
        help="Explicit UTC report-generation timestamp",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional output file; an existing file is never overwritten",
    )

    args = parser.parse_args()

    try:
        record = build_dry_run_record(
            policy=load_json(args.policy),
            environment=load_json(args.environment),
            kafka_config=load_json(args.kafka_config),
            readiness_evidence=load_json(args.readiness_evidence),
            kafka_candidate_plan=load_json(args.kafka_candidate_plan),
            partition_plan=load_json(args.partition_plan),
            generated_at_utc=args.generated_at_utc,
        )

        schema_path = ROOT / "schemas/stage23-dry-run-record.schema.json"
        schema = load_json(schema_path)

        jsonschema.Draft202012Validator(
            schema,
            format_checker=jsonschema.FormatChecker(),
        ).validate(record)

        serialized = json.dumps(record, indent=2, sort_keys=True) + "\n"

        if args.output:
            with args.output.open("x", encoding="utf-8") as output_file:
                output_file.write(serialized)
            print(
                f"PASS: dry-run record written to {args.output}; "
                f"decision={record['decision']}"
            )
        else:
            print(serialized, end="")

        return 0

    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        OverflowError,
        jsonschema.ValidationError,
    ) as exc:
        print(
            json.dumps({
                "decision": "INVALID_INPUT",
                "execution_authorized": False,
                "error": str(exc),
            }, indent=2, sort_keys=True),
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

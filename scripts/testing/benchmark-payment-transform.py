#!/usr/bin/env python3
# Run a bounded synthetic DuckDB transformation benchmark using temporary outputs.
import argparse
import statistics
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from global_banking_pipeline.transform import build_parquet_outputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Bounded local synthetic payment transform benchmark.")
    parser.add_argument("--rows", type=int, default=5000, help="Synthetic input rows (1..100000).")
    parser.add_argument("--repetitions", type=int, default=3, help="Repetitions (1..10).")
    args = parser.parse_args()
    if not 1 <= args.rows <= 100000:
        parser.error("--rows must be between 1 and 100000 for this laptop-safe benchmark.")
    if not 1 <= args.repetitions <= 10:
        parser.error("--repetitions must be between 1 and 10.")

    currencies = ("EUR", "USD", "GBP")
    events = [
        {
            "event_id": f"GBG-BENCH-EVT-{index:08d}",
            "currency_code": currencies[index % len(currencies)],
            "amount_minor_units": 100 + (index % 10000),
        }
        for index in range(args.rows)
    ]

    durations = []
    for repetition in range(args.repetitions):
        with tempfile.TemporaryDirectory(prefix="gbg-stage19-bench-") as directory:
            started = time.perf_counter()
            result = build_parquet_outputs(events, Path(directory), f"bench-{repetition + 1}")
            durations.append(time.perf_counter() - started)
            if result["silver_rows"] != args.rows:
                raise RuntimeError("Silver row count differs from the generated benchmark input.")

    median_seconds = statistics.median(durations)
    throughput = args.rows / median_seconds if median_seconds > 0 else 0.0
    print("STAGE 19 LOCAL BENCHMARK (synthetic DuckDB transform only)")
    print(f"rows={args.rows}")
    print(f"repetitions={args.repetitions}")
    print("runtime_seconds=" + ",".join(f"{item:.4f}" for item in durations))
    print(f"median_runtime_seconds={median_seconds:.4f}")
    print(f"median_rows_per_second={throughput:.2f}")
    print("scope=local laptop; not a production-scale or SLO certification")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

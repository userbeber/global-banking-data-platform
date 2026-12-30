#!/usr/bin/env python3
"""Verify local Parquet files and S3 objects from the latest Stage 16 run."""

# Import JSON, paths and system support.
import json
import sys
from pathlib import Path

# Add the repository source directory to Python's import path.
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

# Import DuckDB for Parquet readback.
import duckdb

# Import local settings and S3 client helpers.
from global_banking_pipeline.settings import load_settings
from global_banking_pipeline.storage import create_s3_client


# Verify local and remote outputs from the latest completed run.
def main() -> int:
    # Locate the latest run pointer.
    latest_path = ROOT / "artifacts" / "stage16" / "latest-run.json"

    # Stop if no successful run report exists.
    if not latest_path.is_file():
        raise FileNotFoundError("No Stage 16 latest-run.json report was found.")

    # Read the run report location.
    pointer = json.loads(latest_path.read_text(encoding="utf-8"))

    # Read the full run report.
    report_path = Path(pointer["run_report"])
    report = json.loads(report_path.read_text(encoding="utf-8"))

    # Confirm the previous run reached completed state.
    if report["status"] != "completed":
        raise RuntimeError("Latest Stage 16 run is not marked completed.")

    # Load the local settings.
    settings = load_settings(ROOT)

    # Create the S3 client.
    s3_client = create_s3_client(settings)

    # Verify every Bronze object exists remotely.
    for key in report["bronze_objects"]:
        s3_client.head_object(Bucket=settings.s3_bucket, Key=key)

    # Verify Quarantine objects when present.
    for key in report["quarantine_objects"]:
        s3_client.head_object(Bucket=settings.s3_bucket, Key=key)

    # Verify the manifest object.
    s3_client.head_object(
        Bucket=settings.s3_bucket,
        Key=report["manifest_object"],
    )

    # Verify Silver and Gold object existence and local Parquet readback when available.
    transform = report.get("transform")
    if transform:
        # Verify the Silver object exists in the bucket.
        s3_client.head_object(
            Bucket=settings.s3_bucket,
            Key=report["silver_object"],
        )

        # Verify the Gold object exists in the bucket.
        s3_client.head_object(
            Bucket=settings.s3_bucket,
            Key=report["gold_object"],
        )

        # Open an in-memory DuckDB connection for readback.
        connection = duckdb.connect(database=":memory:")

        # Read Silver and Gold row counts from local Parquet files.
        try:
            # Read the Silver Parquet file using a bound path parameter.
            silver_rows = connection.execute(
                "SELECT COUNT(*) FROM read_parquet(?)",
                [transform["silver_path"]],
            ).fetchone()[0]

            # Read the Gold Parquet file using a bound path parameter.
            gold_rows = connection.execute(
                "SELECT COUNT(*) FROM read_parquet(?)",
                [transform["gold_path"]],
            ).fetchone()[0]
        finally:
            # Close DuckDB after validation.
            connection.close()

        # Compare the Silver count with the manifest.
        if silver_rows != transform["silver_rows"]:
            raise RuntimeError("Silver Parquet readback count differs from the manifest.")

        # Compare the Gold count with the manifest.
        if gold_rows != transform["gold_rows"]:
            raise RuntimeError("Gold Parquet readback count differs from the manifest.")

        # Print only count-based verification evidence.
        print(f"PASS: Silver Parquet readback rows={silver_rows}")
        print(f"PASS: Gold Parquet readback rows={gold_rows}")

    # Report the successful remote object verification.
    print(f"PASS: Bronze objects verified={len(report['bronze_objects'])}")
    print(f"PASS: Quarantine objects verified={len(report['quarantine_objects'])}")
    print("PASS: Run manifest exists in object storage")
    print("STAGE 16 OUTPUT VERIFICATION: PASS")

    # Return a successful process status.
    return 0


# Run the verifier when invoked directly.
if __name__ == "__main__":
    try:
        # Execute the verification.
        raise SystemExit(main())
    except Exception as exc:
        # Print an actionable error without exposing credentials.
        print(f"ERROR: Output verification failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

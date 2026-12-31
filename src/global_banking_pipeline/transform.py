"""Build Silver and Gold Parquet outputs with DuckDB."""

# Import JSON, filesystem and typing helpers.
import json
from pathlib import Path
from typing import Any

# Import DuckDB for local analytical transformations.
import duckdb


# Escape a filesystem path for safe insertion into a SQL string literal.
def sql_path(path: Path) -> str:
    # Escape single quotes to prevent SQL string literal termination.
    return "'" + str(path.resolve()).replace("'", "''") + "'"


# Build Parquet outputs from validated enriched payment event dictionaries.
def build_parquet_outputs(
    events: list[dict[str, Any]],
    output_dir: Path,
    run_id: str,
) -> dict[str, Any]:
    # Reject an empty batch because this transformation expects at least one valid event.
    if not events:
        raise ValueError("Cannot build Silver and Gold outputs from an empty event batch.")

    # Create the run-specific output directory.
    output_dir.mkdir(parents=True, exist_ok=True)

    # Define the local newline-delimited JSON input file.
    input_path = output_dir / "silver-input.ndjson"

    # Define the Silver Parquet output file.
    silver_path = output_dir / "silver-payment-events.parquet"

    # Define the Gold Parquet output file.
    gold_path = output_dir / "gold-payment-currency-summary.parquet"

    # Write one enriched event object per line for DuckDB JSON ingestion.
    with input_path.open("w", encoding="utf-8", newline="\n") as destination:
        for event in events:
            destination.write(
                json.dumps(event, sort_keys=True, separators=(",", ":"), default=str)
                + "\n"
            )

    # Open an in-memory DuckDB database for the bounded local batch.
    connection = duckdb.connect(database=":memory:")

    # Always close the DuckDB connection even if a transformation fails.
    try:
        # Load the NDJSON events as a temporary source table.
        connection.execute(
            f"CREATE TABLE source_events AS "
            f"SELECT * FROM read_json_auto({sql_path(input_path)})"
        )

        # Confirm that expected banking fields were inferred from the event.
        column_names = {
            row[0] for row in connection.execute("DESCRIBE source_events").fetchall()
        }

        # Define the minimum event columns required for this implementation.
        required_columns = {
            "event_id",
            "currency_code",
            "amount_minor_units",
        }

        # Stop if the input schema does not expose the required fields.
        missing_columns = required_columns - column_names
        if missing_columns:
            raise ValueError(
                "Stage 12 event is missing DuckDB columns: "
                + ", ".join(sorted(missing_columns))
            )

        # Create Silver with typed amount columns and pipeline provenance.
        connection.execute(
            """
            CREATE TABLE silver_payment_events AS
            SELECT
                *,
                TRY_CAST(amount_minor_units AS BIGINT) AS amount_minor_units_normalized,
                CAST(TRY_CAST(amount_minor_units AS BIGINT) AS DECIMAL(38, 0))
                    / 100 AS amount_major_units_derived
            FROM source_events
            """
        )

        # Count Silver rows and invalid required values.
        silver_rows, invalid_rows = connection.execute(
            """
            SELECT
                COUNT(*),
                COUNT(*) FILTER (
                    WHERE event_id IS NULL
                       OR currency_code IS NULL
                       OR NOT regexp_full_match(currency_code, '[A-Z]{3}')
                       OR amount_minor_units_normalized IS NULL
                       OR amount_minor_units_normalized < 0
                )
            FROM silver_payment_events
            """
        ).fetchone()

        # Reject any semantic quality failure before Gold publication.
        if invalid_rows:
            raise ValueError(
                f"Silver quality gate failed: {invalid_rows} row(s) have invalid required values."
            )

        # Reject duplicate event identifiers before any monetary aggregation.
        duplicate_event_id_groups = connection.execute(
            """
            SELECT COUNT(*)
            FROM (
                SELECT event_id
                FROM silver_payment_events
                GROUP BY event_id
                HAVING COUNT(*) > 1
            )
            """
        ).fetchone()[0]

        # Stop when the same immutable event was supplied more than once.
        if duplicate_event_id_groups:
            raise ValueError(
                "Silver quality gate failed: "
                f"{duplicate_event_id_groups} duplicate event_id group(s) were found."
            )

        # Create Gold with one row per currency code and no cross-currency sum.
        connection.execute(
            """
            CREATE TABLE gold_payment_currency_summary AS
            SELECT
                currency_code,
                COUNT(DISTINCT event_id) AS payment_event_count,
                SUM(CAST(amount_minor_units_normalized AS DECIMAL(38, 0)))
                    AS total_amount_minor_units,
                ? AS pipeline_run_id
            FROM silver_payment_events
            GROUP BY currency_code
            ORDER BY currency_code
            """,
            [run_id],
        )

        # Write Silver as Zstandard-compressed Parquet.
        connection.execute(
            f"COPY silver_payment_events TO {sql_path(silver_path)} "
            "(FORMAT PARQUET, COMPRESSION ZSTD)"
        )

        # Write Gold as Zstandard-compressed Parquet.
        connection.execute(
            f"COPY gold_payment_currency_summary TO {sql_path(gold_path)} "
            "(FORMAT PARQUET, COMPRESSION ZSTD)"
        )

        # Read the Silver Parquet file back to validate physical output.
        silver_readback_rows = connection.execute(
            f"SELECT COUNT(*) FROM read_parquet({sql_path(silver_path)})"
        ).fetchone()[0]

        # Read the Gold Parquet file back to validate physical output.
        gold_rows = connection.execute(
            f"SELECT COUNT(*) FROM read_parquet({sql_path(gold_path)})"
        ).fetchone()[0]

        # Collect the currency totals from the Gold table.
        totals = connection.execute(
            """
            SELECT currency_code, payment_event_count, total_amount_minor_units
            FROM gold_payment_currency_summary
            ORDER BY currency_code
            """
        ).fetchall()

        # Return file paths, counts and totals for the manifest.
        return {
            "input_path": str(input_path),
            "silver_path": str(silver_path),
            "gold_path": str(gold_path),
            "silver_rows": int(silver_rows),
            "silver_readback_rows": int(silver_readback_rows),
            "gold_rows": int(gold_rows),
            "invalid_silver_rows": int(invalid_rows),
            "totals_by_currency": [
                {
                    "currency_code": row[0],
                    "payment_event_count": int(row[1]),
                    "total_amount_minor_units": str(row[2]),
                }
                for row in totals
            ],
        }

    # Close the in-memory analytical database in all cases.
    finally:
        connection.close()

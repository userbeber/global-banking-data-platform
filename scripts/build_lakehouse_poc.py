"""Build a small Bronze/Silver/Gold Parquet proof of concept.

This demonstrates file-based medallion processing with DuckDB. It does not
create Iceberg tables or prove Iceberg catalog/transaction semantics.
"""

# Import the JSON module to write a machine-readable validation report.
import json

# Import pathlib to build operating-system-independent paths.
from pathlib import Path

# Import shutil to recreate only the generated proof-of-concept output directory.
import shutil

# Import DuckDB as the lightweight local SQL execution engine.
import duckdb

# Resolve the repository root from this script's location.
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

# Locate the synthetic source CSV fixtures committed with the project.
SOURCE_DIRECTORY = REPOSITORY_ROOT / "data" / "lakehouse-poc" / "source"

# Locate the generated output directory under the repository artifacts folder.
OUTPUT_DIRECTORY = REPOSITORY_ROOT / "artifacts" / "lakehouse-poc"

# Define the Bronze output directory for source-aligned records.
BRONZE_DIRECTORY = OUTPUT_DIRECTORY / "bronze"

# Define the Silver output directory for typed and deduplicated records.
SILVER_DIRECTORY = OUTPUT_DIRECTORY / "silver"

# Define the Gold output directory for business-ready aggregates.
GOLD_DIRECTORY = OUTPUT_DIRECTORY / "gold"

# Define the report path for automated validation evidence.
REPORT_PATH = OUTPUT_DIRECTORY / "validation-report.json"

# Define the expected number of synthetic source customers.
EXPECTED_CUSTOMERS = 3

# Define the expected payment row count, including the intentional replay.
EXPECTED_BRONZE_PAYMENTS = 6

# Define the expected unique payment event count after de-duplication.
EXPECTED_SILVER_PAYMENTS = 5

# Define the expected aggregate row count by date, currency and status.
EXPECTED_GOLD_ROWS = 5

# Convert a filesystem path into a safely quoted SQL string literal.
def sql_path(path: Path) -> str:
    # Escape single quotes so the path can be embedded safely in SQL.
    return "'" + str(path).replace("'", "''") + "'"

# Stop with a useful message when a required source fixture is missing.
def require_file(path: Path) -> None:
    # Check that the path exists and is a regular file.
    if not path.is_file():
        # Explain which required fixture must be restored.
        raise FileNotFoundError(f"Required synthetic source file not found: {path}")

# Remove only the generated Stage 11 output directory for a repeatable run.
if OUTPUT_DIRECTORY.exists():
    # Delete prior generated Parquet files and the prior report, not source data.
    shutil.rmtree(OUTPUT_DIRECTORY)

# Create the three medallion output directories.
for directory in (BRONZE_DIRECTORY, SILVER_DIRECTORY, GOLD_DIRECTORY):
    # Create the directory and any missing parent directories.
    directory.mkdir(parents=True, exist_ok=True)

# Identify the source customer fixture.
CUSTOMERS_CSV = SOURCE_DIRECTORY / "customers.csv"

# Identify the source payment fixture.
PAYMENTS_CSV = SOURCE_DIRECTORY / "payments.csv"

# Verify that both synthetic source fixtures are available.
require_file(CUSTOMERS_CSV)

# Verify that the synthetic payment fixture is available.
require_file(PAYMENTS_CSV)

# Define every output Parquet path before running SQL.
BRONZE_CUSTOMERS_PARQUET = BRONZE_DIRECTORY / "customers.parquet"

# Define the Bronze payment output path.
BRONZE_PAYMENTS_PARQUET = BRONZE_DIRECTORY / "payments.parquet"

# Define the Silver customer output path.
SILVER_CUSTOMERS_PARQUET = SILVER_DIRECTORY / "customers.parquet"

# Define the Silver payment output path.
SILVER_PAYMENTS_PARQUET = SILVER_DIRECTORY / "payments.parquet"

# Define the Gold payment aggregate output path.
GOLD_PAYMENT_DAILY_PARQUET = GOLD_DIRECTORY / "payment_daily_summary.parquet"

# Open an in-memory DuckDB connection so the small proof uses minimal local resources.
with duckdb.connect(database=":memory:") as connection:
    # Create the Bronze customer table while preserving source columns as strings.
    connection.execute(
        "CREATE TABLE bronze_customers AS "
        "SELECT *, current_timestamp AS ingestion_ts, "
        "'crm_simulator' AS source_system "
        f"FROM read_csv_auto({sql_path(CUSTOMERS_CSV)}, header=true, all_varchar=true)"
    )

    # Create the Bronze payment table while preserving source values as strings.
    connection.execute(
        "CREATE TABLE bronze_payments AS "
        "SELECT *, current_timestamp AS ingestion_ts, "
        "'payment_simulator' AS source_system "
        f"FROM read_csv_auto({sql_path(PAYMENTS_CSV)}, header=true, all_varchar=true)"
    )

    # Write source-aligned customer records to a compressed Parquet file.
    connection.execute(
        f"COPY bronze_customers TO {sql_path(BRONZE_CUSTOMERS_PARQUET)} "
        "(FORMAT PARQUET, COMPRESSION ZSTD)"
    )

    # Write source-aligned payment records, including the replay duplicate, to Parquet.
    connection.execute(
        f"COPY bronze_payments TO {sql_path(BRONZE_PAYMENTS_PARQUET)} "
        "(FORMAT PARQUET, COMPRESSION ZSTD)"
    )

    # Create a typed Silver customer table and trim source strings.
    connection.execute(
        "CREATE TABLE silver_customers AS "
        "SELECT trim(customer_id) AS customer_id, "
        "upper(trim(country_code)) AS country_code, "
        "upper(trim(segment)) AS customer_segment, "
        "try_strptime(trim(created_at), '%Y-%m-%dT%H:%M:%S') AS created_at "
        "FROM bronze_customers "
        "WHERE nullif(trim(customer_id), '') IS NOT NULL "
        "AND nullif(trim(country_code), '') IS NOT NULL"
    )

    # Create typed, de-duplicated Silver payment records using the latest source update.
    connection.execute(
        "CREATE TABLE silver_payments AS "
        "WITH parsed AS ( "
        "SELECT trim(event_id) AS event_id, "
        "trim(payment_id) AS payment_id, "
        "trim(customer_id) AS customer_id, "
        "try_strptime(trim(occurred_at), '%Y-%m-%dT%H:%M:%S') AS occurred_at, "
        "try_strptime(trim(source_updated_at), '%Y-%m-%dT%H:%M:%S') AS source_updated_at, "
        "try_cast(trim(amount) AS DECIMAL(18,2)) AS amount, "
        "upper(trim(currency_code)) AS currency_code, "
        "upper(trim(status)) AS status, "
        "upper(trim(country_code)) AS country_code, "
        "row_number() OVER (PARTITION BY trim(event_id) "
        "ORDER BY try_strptime(trim(source_updated_at), '%Y-%m-%dT%H:%M:%S') DESC) AS row_number "
        "FROM bronze_payments "
        ") "
        "SELECT event_id, payment_id, customer_id, occurred_at, source_updated_at, "
        "amount, currency_code, status, country_code "
        "FROM parsed "
        "WHERE row_number = 1 "
        "AND nullif(event_id, '') IS NOT NULL "
        "AND nullif(payment_id, '') IS NOT NULL "
        "AND occurred_at IS NOT NULL "
        "AND source_updated_at IS NOT NULL "
        "AND amount > 0 "
        "AND currency_code IS NOT NULL "
        "AND status IS NOT NULL"
    )

    # Create a Gold daily payment summary at date, currency and status grain.
    connection.execute(
        "CREATE TABLE gold_payment_daily_summary AS "
        "SELECT CAST(occurred_at AS DATE) AS payment_date, "
        "country_code, currency_code, status, "
        "count(*) AS payment_count, "
        "sum(amount) AS gross_amount "
        "FROM silver_payments "
        "GROUP BY CAST(occurred_at AS DATE), country_code, currency_code, status "
        "ORDER BY payment_date, currency_code, status"
    )

    # Write the typed customer table to the Silver Parquet zone.
    connection.execute(
        f"COPY silver_customers TO {sql_path(SILVER_CUSTOMERS_PARQUET)} "
        "(FORMAT PARQUET, COMPRESSION ZSTD)"
    )

    # Write the deduplicated payment table to the Silver Parquet zone.
    connection.execute(
        f"COPY silver_payments TO {sql_path(SILVER_PAYMENTS_PARQUET)} "
        "(FORMAT PARQUET, COMPRESSION ZSTD)"
    )

    # Write the business-ready daily summary to the Gold Parquet zone.
    connection.execute(
        f"COPY gold_payment_daily_summary TO {sql_path(GOLD_PAYMENT_DAILY_PARQUET)} "
        "(FORMAT PARQUET, COMPRESSION ZSTD)"
    )

    # Count the source customer rows in Bronze.
    bronze_customer_count = connection.execute(
        "SELECT count(*) FROM bronze_customers"
    ).fetchone()[0]

    # Count the source payment rows in Bronze, including the replay duplicate.
    bronze_payment_count = connection.execute(
        "SELECT count(*) FROM bronze_payments"
    ).fetchone()[0]

    # Count the valid and standardized customer rows in Silver.
    silver_customer_count = connection.execute(
        "SELECT count(*) FROM silver_customers"
    ).fetchone()[0]

    # Count distinct cleaned payment events in Silver.
    silver_payment_count = connection.execute(
        "SELECT count(*) FROM silver_payments"
    ).fetchone()[0]

    # Count Gold aggregate rows.
    gold_row_count = connection.execute(
        "SELECT count(*) FROM gold_payment_daily_summary"
    ).fetchone()[0]

    # Count invalid or non-positive payment amounts in Silver.
    invalid_payment_amount_count = connection.execute(
        "SELECT count(*) FROM silver_payments WHERE amount IS NULL OR amount <= 0"
    ).fetchone()[0]

    # Count duplicate event keys remaining in Silver.
    duplicate_silver_event_count = connection.execute(
        "SELECT count(*) FROM ( "
        "SELECT event_id FROM silver_payments "
        "GROUP BY event_id HAVING count(*) > 1"
        ")"
    ).fetchone()[0]

    # Count null event identifiers remaining in Silver.
    null_silver_event_count = connection.execute(
        "SELECT count(*) FROM silver_payments WHERE event_id IS NULL"
    ).fetchone()[0]

    # Read the written Parquet files back to prove they are queryable.
    parquet_payment_count = connection.execute(
        f"SELECT count(*) FROM read_parquet({sql_path(SILVER_PAYMENTS_PARQUET)})"
    ).fetchone()[0]

    # Summarize Gold amounts by currency without mixing currencies.
    gold_currency_totals = connection.execute(
        "SELECT currency_code, sum(gross_amount) AS gross_amount "
        "FROM gold_payment_daily_summary "
        "GROUP BY currency_code ORDER BY currency_code"
    ).fetchall()

# Build a report containing reproducible fixture-level validation results.
report = {
    "proof_of_concept": "DuckDB + Parquet medallion demonstration",
    "not_an_iceberg_implementation": True,
    "bronze_customer_rows": bronze_customer_count,
    "bronze_payment_rows": bronze_payment_count,
    "silver_customer_rows": silver_customer_count,
    "silver_payment_rows": silver_payment_count,
    "gold_payment_summary_rows": gold_row_count,
    "invalid_payment_amount_rows_in_silver": invalid_payment_amount_count,
    "duplicate_silver_event_keys": duplicate_silver_event_count,
    "null_silver_event_keys": null_silver_event_count,
    "silver_payment_parquet_rows_read_back": parquet_payment_count,
    "gold_totals_by_currency": [
        {"currency_code": currency, "gross_amount": str(amount)}
        for currency, amount in gold_currency_totals
    ],
}

# Assert the expected number of Bronze customer rows.
assert bronze_customer_count == EXPECTED_CUSTOMERS, report

# Assert the Bronze payment row count includes the intentional replay.
assert bronze_payment_count == EXPECTED_BRONZE_PAYMENTS, report

# Assert the expected number of Silver customer rows.
assert silver_customer_count == EXPECTED_CUSTOMERS, report

# Assert de-duplication reduced payment events to the expected unique count.
assert silver_payment_count == EXPECTED_SILVER_PAYMENTS, report

# Assert the Gold aggregate contains the expected number of groups.
assert gold_row_count == EXPECTED_GOLD_ROWS, report

# Assert there are no invalid amounts in the Silver output.
assert invalid_payment_amount_count == 0, report

# Assert no duplicate event keys remain in Silver.
assert duplicate_silver_event_count == 0, report

# Assert no Silver payment event identifier is null.
assert null_silver_event_count == 0, report

# Assert the saved Silver Parquet file can be read and has the expected rows.
assert parquet_payment_count == EXPECTED_SILVER_PAYMENTS, report

# Save the JSON report so the result can be reviewed and retained as evidence.
REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

# Print the report to the terminal for the learner.
print(json.dumps(report, indent=2))

# Print a final status message after every assertion succeeds.
print("STAGE 11 LOCAL PARQUET MEDALLION PROOF OF CONCEPT: PASS")

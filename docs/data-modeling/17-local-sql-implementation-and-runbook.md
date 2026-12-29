# 17 — Local SQL Implementation and Runbook

## Purpose

Run the Stage 10 relational reference DDL against PostgreSQL 16 in a disposable local development database. Do not use production credentials or real customer data.

## Example: start a disposable PostgreSQL container

```bash
# Start a PostgreSQL 16 container for local development only.
docker run --name bank-postgres -e POSTGRES_USER=bankdev -e POSTGRES_PASSWORD=local_only_change_me -e POSTGRES_DB=banking_dev -p 127.0.0.1:5432:5432 -d postgres:16

# Wait until PostgreSQL reports that it is ready.
docker exec bank-postgres pg_isready -U bankdev -d banking_dev
```

The example password is for a disposable local container only. Do not reuse it, commit it in configuration, or expose the port on an untrusted network. For a hardened setup, store credentials outside source control and bind only to localhost.

## Apply DDL

```bash
# Navigate to the repository.
cd ~/projects/global-banking-data-platform

# Set the name of the disposable PostgreSQL container.
export PG_CONTAINER=bank-postgres

# Set the local database name.
export PG_DATABASE=banking_dev

# Set the local database user.
export PG_USER=bankdev

# Apply all DDL files in lexical order.
bash scripts/validate_stage10_sql.sh
```

## Load synthetic fixtures

```bash
# Load a small, repeatable set of fictional banking records for validation.
docker exec -i "$PG_CONTAINER" psql -v ON_ERROR_STOP=1 -U "$PG_USER" -d "$PG_DATABASE" < sql/seed/001_synthetic_banking_fixtures.sql
```

The fixture uses fictional identifiers and values only. It creates one party/customer/account, a payment lifecycle event, fraud and AML examples, a loan facility, a balanced ledger journal, and corresponding analytical dimension/fact rows. It is not a realistic personal-data sample or a performance benchmark. The model explicitly allows the instructed payment currency to differ from the debit account currency; a cross-currency conversion must retain its FX-rate provenance.

## Run integrity queries

```bash
# Run all integrity validation SQL files against the local database.
for sql_file in sql/validation/*.sql; do
  # Print the SQL file currently being executed.
  printf '\nRunning %s\n' "$sql_file"

  # Execute the query and stop if PostgreSQL reports an error.
  docker exec -i "$PG_CONTAINER" psql -v ON_ERROR_STOP=1 -U "$PG_USER" -d "$PG_DATABASE" < "$sql_file"
done
```

Some checks return no rows when no synthetic rows exist; this means there are no detected violations in the empty database, not that end-to-end quality has been proven. Seed controlled test fixtures in later implementation stages.

## Reset the disposable database

```bash
# Stop and remove only the named disposable PostgreSQL container.
docker rm -f bank-postgres
```

Never run the removal command against a container that holds data you need. The container is disposable and no persistent volume is configured in this example.

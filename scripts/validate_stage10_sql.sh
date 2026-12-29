#!/usr/bin/env bash
# Stop the script when a command fails, an unset variable is used, or a pipeline fails.
set -euo pipefail

# Resolve the repository root from the location of this script.
REPOSITORY_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Read the PostgreSQL container name from the environment or use the documented local default.
PG_CONTAINER="${PG_CONTAINER:-bank-postgres}"

# Read the PostgreSQL database name from the environment or use the documented local default.
PG_DATABASE="${PG_DATABASE:-banking_dev}"

# Read the PostgreSQL user from the environment or use the documented local default.
PG_USER="${PG_USER:-bankdev}"

# Confirm that Docker is installed before trying to access the database container.
command -v docker >/dev/null 2>&1 || { echo "Docker CLI is required." >&2; exit 1; }

# Confirm that the requested PostgreSQL container is running and accessible.
docker exec "${PG_CONTAINER}" pg_isready -U "${PG_USER}" -d "${PG_DATABASE}"

# Apply the DDL files in lexical order so that referenced schemas and tables exist first.
for sql_file in "${REPOSITORY_ROOT}"/sql/ddl/*.sql; do
    # Print the name of the DDL file currently being applied.
    printf '\nApplying %s\n' "${sql_file}"

    # Execute the SQL and stop immediately if PostgreSQL reports an error.
    docker exec -i "${PG_CONTAINER}" psql -v ON_ERROR_STOP=1 -U "${PG_USER}" -d "${PG_DATABASE}" < "${sql_file}"
done

# Apply the repeatable synthetic fixtures after every table has been created.
for sql_file in "${REPOSITORY_ROOT}"/sql/seed/*.sql; do
    # Print the name of the seed file currently being loaded.
    printf '\nLoading %s\n' "${sql_file}"

    # Execute the fixture data and stop if PostgreSQL reports an error.
    docker exec -i "${PG_CONTAINER}" psql -v ON_ERROR_STOP=1 -U "${PG_USER}" -d "${PG_DATABASE}" < "${sql_file}"
done

# Report successful DDL and fixture application without claiming production-scale validation.
echo "Stage 10 DDL and synthetic fixture loading completed successfully."
echo "Run the SQL files in sql/validation/ to inspect model integrity and reconciliation checks."

#!/usr/bin/env bash
# Validate the local Airflow install and DAG import state; does not start the service.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/airflow-env.sh"
AIRFLOW_BIN="${GLOBAL_BANKING_AIRFLOW_VENV}/bin/airflow"

if [[ ! -x "${AIRFLOW_BIN}" ]]; then
    echo "ERROR: Airflow is not installed. Run install-airflow.sh." >&2
    exit 1
fi
if [[ ! -x "${GLOBAL_BANKING_PROJECT_PYTHON}" ]]; then
    echo "ERROR: The existing project .venv is missing." >&2
    exit 1
fi

VERSION="$("${AIRFLOW_BIN}" version | tail -n 1 | tr -d '\r')"
[[ "${VERSION}" == "3.4.1" ]] || { echo "ERROR: Expected Airflow 3.4.1; got ${VERSION}." >&2; exit 1; }

# Initialize/migrate only the isolated Stage 22 SQLite metadata database.
mkdir -p "${AIRFLOW_HOME}"
chmod 700 "${REPO_ROOT}/artifacts/stage22" "${AIRFLOW_HOME}"
"${AIRFLOW_BIN}" db migrate

# Parse and display DAG import errors; fail when the command reports errors.
IMPORT_ERRORS="$("${AIRFLOW_BIN}" dags list-import-errors 2>&1)" || {
    printf '%s\n' "${IMPORT_ERRORS}"
    exit 1
}
printf '%s\n' "${IMPORT_ERRORS}"

DAG_LIST="$("${AIRFLOW_BIN}" dags list 2>&1)" || {
    printf '%s\n' "${DAG_LIST}"
    exit 1
}
printf '%s\n' "${DAG_LIST}"
for dag_id in global_banking_payment_pipeline global_banking_payment_smoke; do
    if ! printf '%s\n' "${DAG_LIST}" | grep -Fq "${dag_id}"; then
        echo "ERROR: Expected DAG not listed: ${dag_id}" >&2
        exit 1
    fi
done

echo "PASS: Airflow version, isolated metadata DB and both Stage 22 DAGs validated."

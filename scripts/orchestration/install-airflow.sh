#!/usr/bin/env bash
# Install the pinned Airflow version into a separate ignored virtual environment.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
source "${SCRIPT_DIR}/airflow-env.sh"

AIRFLOW_VERSION="3.4.1"
PYTHON_BIN="${PYTHON_BIN:-python3.14}"
CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-3.14.txt"

if ! command -v "${PYTHON_BIN}" >/dev/null 2>&1; then
    echo "ERROR: ${PYTHON_BIN} is required. Do not install Airflow into the project .venv." >&2
    exit 1
fi

PYTHON_VERSION="$(${PYTHON_BIN} -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
if [[ "${PYTHON_VERSION}" != "3.14" ]]; then
    echo "ERROR: Airflow ${AIRFLOW_VERSION} package is pinned for Python 3.14; found ${PYTHON_VERSION}." >&2
    exit 1
fi

mkdir -p "${REPO_ROOT}/artifacts/stage22"
if [[ ! -x "${GLOBAL_BANKING_AIRFLOW_VENV}/bin/python" ]]; then
    "${PYTHON_BIN}" -m venv "${GLOBAL_BANKING_AIRFLOW_VENV}"
fi

AIRFLOW_PYTHON="${GLOBAL_BANKING_AIRFLOW_VENV}/bin/python"
"${AIRFLOW_PYTHON}" -m pip install --upgrade pip
"${AIRFLOW_PYTHON}" -m pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"

INSTALLED_VERSION="$("${GLOBAL_BANKING_AIRFLOW_VENV}/bin/airflow" version | tail -n 1 | tr -d '\r')"
if [[ "${INSTALLED_VERSION}" != "${AIRFLOW_VERSION}" ]]; then
    echo "ERROR: Expected Airflow ${AIRFLOW_VERSION}; found ${INSTALLED_VERSION}." >&2
    exit 1
fi

chmod 700 "${REPO_ROOT}/artifacts/stage22"
echo "PASS: Apache Airflow ${AIRFLOW_VERSION} installed in the isolated Stage 22 virtual environment."
echo "Project .venv was not modified."

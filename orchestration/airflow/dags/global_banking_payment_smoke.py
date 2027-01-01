"""Manual-only synthetic event smoke DAG; never scheduled automatically."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
from datetime import timedelta

import pendulum
from airflow.sdk import Param, get_current_context, dag, task

PROJECT_ROOT = Path(
    os.environ.get("GLOBAL_BANKING_PROJECT_ROOT", Path(__file__).resolve().parents[3])
).resolve()
PROJECT_PYTHON = Path(
    os.environ.get("GLOBAL_BANKING_PROJECT_PYTHON", PROJECT_ROOT / ".venv/bin/python")
).resolve()
FIXTURE = PROJECT_ROOT / "data/contracts/examples/payment-event-v1-valid.json"


def run_project_script(relative_path: str, *arguments: str) -> None:
    script_path = PROJECT_ROOT / relative_path
    if not script_path.is_file():
        raise FileNotFoundError(f"Project script is missing: {relative_path}")
    if not PROJECT_PYTHON.is_file():
        raise FileNotFoundError("The existing project .venv/bin/python was not found")
    subprocess.run(
        [str(PROJECT_PYTHON), str(script_path), *arguments],
        cwd=PROJECT_ROOT,
        text=True,
        check=True,
        env=os.environ.copy(),
    )


@dag(
    dag_id="global_banking_payment_smoke",
    description="Manual-only end-to-end smoke DAG using one committed synthetic payment fixture.",
    schedule=None,
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=False,
    is_paused_upon_creation=True,
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=timedelta(minutes=30),
    default_args={
        "owner": "global-banking-data-platform",
        "depends_on_past": False,
        "retries": 0,
        "execution_timeout": timedelta(minutes=20),
    },
    params={
        "max_messages": Param(1, type="integer", minimum=1, maximum=10),
        "idle_timeout_seconds": Param(20, type="integer", minimum=5, maximum=120),
    },
    tags=["global-banking", "payments", "synthetic-smoke", "manual-only"],
)
def global_banking_payment_smoke():
    """Publish one synthetic event, execute the existing pipeline and verify outputs."""

    @task(task_id="preflight", retries=1, retry_delay=timedelta(seconds=20))
    def preflight_task() -> None:
        run_project_script("scripts/orchestration/preflight.py")

    @task(task_id="ensure_payment_topic", retries=1, retry_delay=timedelta(seconds=15))
    def ensure_payment_topic_task() -> None:
        subprocess.run(
            ["bash", str(PROJECT_ROOT / "scripts/pipeline/prepare-topic.sh")],
            cwd=PROJECT_ROOT,
            text=True,
            check=True,
            env=os.environ.copy(),
        )

    @task(task_id="publish_synthetic_fixture", retries=0, execution_timeout=timedelta(minutes=2))
    def publish_synthetic_fixture_task() -> None:
        if not FIXTURE.is_file():
            raise FileNotFoundError("Committed synthetic payment fixture is missing")
        run_project_script(
            "scripts/pipeline/publish_payment_event.py",
            "--fixture", str(FIXTURE),
        )

    @task(task_id="run_bounded_payment_batch", retries=0, execution_timeout=timedelta(minutes=15))
    def run_bounded_payment_batch_task() -> None:
        params = get_current_context()["params"]
        max_messages = int(params["max_messages"])
        idle_timeout_seconds = int(params["idle_timeout_seconds"])
        if not 1 <= max_messages <= 10:
            raise ValueError("smoke DAG max_messages must be between 1 and 10")
        if not 5 <= idle_timeout_seconds <= 120:
            raise ValueError("idle_timeout_seconds must be between 5 and 120")
        run_project_script(
            "scripts/pipeline/run_payment_pipeline.py",
            "--max-messages", str(max_messages),
            "--idle-timeout-seconds", str(idle_timeout_seconds),
        )

    @task(task_id="verify_latest_pipeline_outputs", retries=1, retry_delay=timedelta(seconds=30))
    def verify_latest_pipeline_outputs_task() -> None:
        run_project_script("scripts/pipeline/verify_latest_run.py")

    preflight = preflight_task()
    topic = ensure_payment_topic_task()
    publish = publish_synthetic_fixture_task()
    pipeline = run_bounded_payment_batch_task()
    verify = verify_latest_pipeline_outputs_task()
    preflight >> topic >> publish >> pipeline >> verify


global_banking_payment_smoke()

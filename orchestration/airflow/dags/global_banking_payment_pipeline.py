"""Hourly, data-aware payment batch DAG. Paused on creation until Stage 23 readiness."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
from datetime import timedelta

import pendulum
from airflow.sdk import Param, PokeReturnValue, dag, get_current_context, task

PROJECT_ROOT = Path(
    os.environ.get("GLOBAL_BANKING_PROJECT_ROOT", Path(__file__).resolve().parents[3])
).resolve()
PROJECT_PYTHON = Path(
    os.environ.get("GLOBAL_BANKING_PROJECT_PYTHON", PROJECT_ROOT / ".venv/bin/python")
).resolve()


def run_project_script(relative_path: str, *arguments: str) -> subprocess.CompletedProcess[str]:
    script_path = PROJECT_ROOT / relative_path
    if not script_path.is_file():
        raise FileNotFoundError(f"Project script is missing: {relative_path}")
    if not PROJECT_PYTHON.is_file():
        raise FileNotFoundError("The existing project .venv/bin/python was not found")
    return subprocess.run(
        [str(PROJECT_PYTHON), str(script_path), *arguments],
        cwd=PROJECT_ROOT,
        text=True,
        check=True,
        env=os.environ.copy(),
    )


def run_preflight() -> None:
    run_project_script("scripts/orchestration/preflight.py")


def prepare_topic() -> None:
    subprocess.run(
        ["bash", str(PROJECT_ROOT / "scripts/pipeline/prepare-topic.sh")],
        cwd=PROJECT_ROOT,
        text=True,
        check=True,
        env=os.environ.copy(),
    )


@dag(
    dag_id="global_banking_payment_pipeline",
    description="Data-aware hourly orchestration of the existing Stage 16 payment micro-batch pipeline.",
    schedule="@hourly",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    catchup=False,
    is_paused_upon_creation=True,
    max_active_runs=1,
    max_active_tasks=1,
    dagrun_timeout=timedelta(minutes=45),
    default_args={
        "owner": "global-banking-data-platform",
        "depends_on_past": False,
        "retries": 0,
        "execution_timeout": timedelta(minutes=20),
    },
    params={
        "max_messages": Param(10, type="integer", minimum=1, maximum=500),
        "idle_timeout_seconds": Param(20, type="integer", minimum=5, maximum=120),
    },
    tags=["global-banking", "payments", "redpanda", "seaweedfs", "local"],
)
def global_banking_payment_pipeline():
    """Schedule a bounded processing batch only when the source group has backlog."""

    @task(
        task_id="preflight",
        retries=2,
        retry_delay=timedelta(seconds=20),
        retry_exponential_backoff=True,
        max_retry_delay=timedelta(minutes=2),
        execution_timeout=timedelta(minutes=2),
    )
    def preflight_task() -> None:
        run_preflight()

    @task(
        task_id="ensure_payment_topic",
        retries=1,
        retry_delay=timedelta(seconds=15),
        execution_timeout=timedelta(minutes=2),
    )
    def ensure_payment_topic_task() -> None:
        prepare_topic()

    @task.sensor(
        task_id="wait_for_uncommitted_messages",
        poke_interval=30,
        timeout=900,
        mode="reschedule",
    )
    def wait_for_uncommitted_messages() -> PokeReturnValue:
        result = run_project_script(
            "scripts/orchestration/check-topic-backlog.py", "--json"
        )
        state = json.loads(result.stdout)
        return PokeReturnValue(
            is_done=bool(state["ready"]),
            xcom_value={
                "topic": state["topic"],
                "pending_messages": state["pending_messages"],
                "offsets_modified": state["offsets_modified"],
            },
        )

    @task(
        task_id="run_bounded_payment_batch",
        retries=0,
        execution_timeout=timedelta(minutes=15),
    )
    def run_bounded_payment_batch() -> None:
        params = get_current_context()["params"]
        max_messages = int(params["max_messages"])
        idle_timeout_seconds = int(params["idle_timeout_seconds"])
        run_project_script(
            "scripts/pipeline/run_payment_pipeline.py",
            "--max-messages", str(max_messages),
            "--idle-timeout-seconds", str(idle_timeout_seconds),
        )

    @task(
        task_id="verify_latest_pipeline_outputs",
        retries=1,
        retry_delay=timedelta(seconds=30),
        execution_timeout=timedelta(minutes=5),
    )
    def verify_latest_pipeline_outputs() -> None:
        run_project_script("scripts/pipeline/verify_latest_run.py")

    preflight = preflight_task()
    topic = ensure_payment_topic_task()
    readiness = wait_for_uncommitted_messages()
    pipeline = run_bounded_payment_batch()
    verify = verify_latest_pipeline_outputs()
    preflight >> topic >> readiness >> pipeline >> verify


global_banking_payment_pipeline()

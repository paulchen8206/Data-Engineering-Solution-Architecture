import argparse
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import requests
import snowflake.connector
from dotenv import load_dotenv
import yaml


ROOT_DIR = Path(__file__).resolve().parents[2]
PIPELINE_CONFIG_PATH = ROOT_DIR / "orchestration" / "config" / "pipeline_config.yml"


def load_pipeline_config() -> dict[str, Any]:
    if not PIPELINE_CONFIG_PATH.exists():
        return {}

    with PIPELINE_CONFIG_PATH.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def get_config_value(config: dict[str, Any], *keys: str, default: Any = None) -> Any:
    current: Any = config
    for key in keys:
        if not isinstance(current, dict):
            return default
        current = current.get(key)
    return default if current is None else current


def run_command(cmd: list[str], cwd: Path | None = None) -> None:
    subprocess.run(cmd, check=True, cwd=cwd)


def run_local_producer(config: dict[str, Any]) -> None:
    producer_script_rel = get_config_value(
        config,
        "pipeline",
        "kafka",
        "producer_script",
        default="kafka/scripts/producer.py",
    )
    producer_script = ROOT_DIR / producer_script_rel
    run_command([sys.executable, str(producer_script)])


def trigger_databricks_job(config: dict[str, Any]) -> None:
    host = os.getenv("DATABRICKS_HOST", "").rstrip("/")
    token = os.getenv("DATABRICKS_TOKEN", "")

    job_id_env = get_config_value(
        config,
        "pipeline",
        "databricks",
        "job_id_env",
        default="DATABRICKS_JOB_ID",
    )
    job_id = os.getenv(job_id_env, "")
    poll_interval = int(
        get_config_value(
            config,
            "pipeline",
            "databricks",
            "poll_interval_seconds",
            default=15,
        )
    )

    if not host or not token or not job_id:
        raise RuntimeError(f"DATABRICKS_HOST, DATABRICKS_TOKEN, and {job_id_env} are required")

    run_now_url = f"{host}/api/2.1/jobs/run-now"
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"job_id": int(job_id)}

    response = requests.post(run_now_url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    run_id = response.json()["run_id"]

    get_run_url = f"{host}/api/2.1/jobs/runs/get"

    while True:
        run_resp = requests.get(
            get_run_url,
            headers=headers,
            params={"run_id": run_id},
            timeout=30,
        )
        run_resp.raise_for_status()
        run_data = run_resp.json()

        life_cycle_state = run_data.get("state", {}).get("life_cycle_state", "UNKNOWN")
        result_state = run_data.get("state", {}).get("result_state", "UNKNOWN")

        print(f"Databricks run_id={run_id} life_cycle_state={life_cycle_state} result_state={result_state}")

        if life_cycle_state in {"TERMINATED", "INTERNAL_ERROR", "SKIPPED"}:
            if result_state != "SUCCESS":
                raise RuntimeError(f"Databricks job failed with result_state={result_state}")
            break

        time.sleep(poll_interval)


def run_snowflake_load(config: dict[str, Any]) -> None:
    conn = snowflake.connector.connect(
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        role=os.getenv("SNOWFLAKE_ROLE", "SYSADMIN"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE", "COMPUTE_WH"),
        database=os.getenv("SNOWFLAKE_DATABASE", "ANALYTICS"),
        schema=os.getenv("SNOWFLAKE_SCHEMA", "PUBLIC"),
    )

    load_sql_env = get_config_value(
        config,
        "pipeline",
        "snowflake",
        "load_sql_env",
        default="SNOWFLAKE_LOAD_SQL",
    )
    default_load_sql = get_config_value(
        config,
        "pipeline",
        "snowflake",
        "default_load_sql",
        default="call ANALYTICS.PUBLIC.SP_LOAD_GOLD_TO_SNOWFLAKE();",
    )
    load_sql = os.getenv(
        load_sql_env,
        default_load_sql,
    )

    with conn.cursor() as cursor:
        cursor.execute(load_sql)
        print("Snowflake load SQL executed.")

    conn.close()


def run_dbt_build(config: dict[str, Any]) -> None:
    project_dir = get_config_value(config, "pipeline", "dbt", "project_dir", default="dbt")
    profiles_dir = get_config_value(config, "pipeline", "dbt", "profiles_dir", default="~/.dbt")

    dbt_project_dir = ROOT_DIR / project_dir
    dbt_profiles_dir = str(Path(profiles_dir).expanduser())

    base_cmd = ["uv", "run", "--extra", "dbt", "dbt", "--project-dir", str(dbt_project_dir), "--profiles-dir", dbt_profiles_dir]

    run_command(base_cmd + ["deps"])
    run_command(base_cmd + ["source", "freshness"])
    run_command(base_cmd + ["build"])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Kafka -> Databricks -> Snowflake medallion pipeline")
    parser.add_argument("--skip-producer", action="store_true")
    parser.add_argument("--skip-databricks", action="store_true")
    parser.add_argument("--skip-snowflake", action="store_true")
    parser.add_argument("--skip-dbt", action="store_true")
    return parser.parse_args()


def main() -> None:
    load_dotenv(ROOT_DIR / ".env")
    config = load_pipeline_config()
    args = parse_args()

    if not args.skip_producer:
        print("Step 1: Produce Kafka events")
        run_local_producer(config)

    if not args.skip_databricks:
        print("Step 2: Trigger Databricks medallion workflow")
        trigger_databricks_job(config)

    if not args.skip_snowflake:
        print("Step 3: Execute Snowflake load")
        run_snowflake_load(config)

    if not args.skip_dbt:
        print("Step 4: Run dbt build")
        run_dbt_build(config)

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    main()

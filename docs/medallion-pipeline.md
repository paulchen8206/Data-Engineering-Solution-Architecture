# Medallion Pipeline: Kafka -> Databricks -> Snowflake

This project now includes a runnable orchestration script that executes the following flow:

1. Produce order events into Kafka.
2. Trigger Databricks workflow for Bronze -> Silver -> Gold processing.
3. Execute Snowflake SQL to load Gold output into warehouse tables.
4. Run Databricks smoke tests on Bronze, Silver, and Gold counts.
5. Run dbt source freshness and dbt build for semantic models and tests.

## Assets

- Databricks workflow template: `databricks/workflows/medallion_job.json`
- Databricks notebooks:
  - `databricks/notebooks/kafka_to_bronze.py`
  - `databricks/notebooks/bronze_silver_gold.py`
  - `databricks/notebooks/gold_to_snowflake.py`
  - `databricks/notebooks/smoke_test_medallion.py`
- Orchestrator script: `orchestration/scripts/run_medallion_pipeline.py`

## Databricks Workflow Deployment (GitHub Actions)

- Workflow: `.github/workflows/deploy-databricks-workflow.yml`
- Required secrets:
  - `DATABRICKS_HOST`
  - `DATABRICKS_TOKEN`
  - Optional: `DATABRICKS_WORKFLOW_JOB_ID` for in-place updates

The workflow replaces `<repo>` in notebook paths with the current GitHub repository slug and then:

- calls `jobs/reset` when `DATABRICKS_WORKFLOW_JOB_ID` is set
- calls `jobs/create` otherwise

## Required Environment Variables

- `KAFKA_BOOTSTRAP_SERVERS`
- `KAFKA_TOPIC`
- `DATABRICKS_HOST`
- `DATABRICKS_TOKEN`
- `DATABRICKS_JOB_ID`
- `SNOWFLAKE_ACCOUNT`
- `SNOWFLAKE_USER`
- `SNOWFLAKE_PASSWORD`
- `SNOWFLAKE_ROLE`
- `SNOWFLAKE_WAREHOUSE`
- `SNOWFLAKE_DATABASE`
- `SNOWFLAKE_SCHEMA`
- Optional: `SNOWFLAKE_LOAD_SQL`

## Run

```bash
uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py
```

## Partial Runs

Use skip flags during development:

```bash
uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py --skip-producer
uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py --skip-databricks --skip-snowflake
```

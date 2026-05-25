# Architecture Quickstart

This page is the single setup and execution entry point for the platform.

## 1. Bootstrap

1. Copy [.env.example](../.env.example) to .env and set values.
1. Install Python with uv and sync dependencies:

```bash
uv python install 3.12
uv sync --extra dbt
```

1. Copy [dbt/profiles.yml.example](../dbt/profiles.yml.example) to ~/.dbt/profiles.yml.

## 2. Local Streaming Path

1. Start Kafka stack:

```bash
make up
```

1. Create topic:

```bash
make kafka-topic-create
```

1. Produce and consume sample events:

```bash
make kafka-produce
make kafka-consume
```

Operational assets:

- [docker-compose.yml](../docker-compose.yml)
- [kafka/scripts/producer.py](../kafka/scripts/producer.py)
- [kafka/scripts/consumer.py](../kafka/scripts/consumer.py)
- [kafka/topics/topics.json](../kafka/topics/topics.json)

## 3. dbt Path

Run source freshness and model build:

```bash
make dbt-build
```

Operational assets:

- [dbt/dbt_project.yml](../dbt/dbt_project.yml)
- [dbt/models/sources.yml](../dbt/models/sources.yml)
- [dbt/models/exposures.yml](../dbt/models/exposures.yml)
- [dbt/models/staging/stg_orders.sql](../dbt/models/staging/stg_orders.sql)
- [dbt/models/marts/fct_orders.sql](../dbt/models/marts/fct_orders.sql)

## 4. End-to-End Medallion Path

Run Kafka -> Databricks -> Snowflake -> dbt:

```bash
make medallion-run
```

Run partial paths:

```bash
uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py --skip-producer
uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py --skip-databricks --skip-snowflake
```

Operational assets:

- [orchestration/config/pipeline_config.yml](../orchestration/config/pipeline_config.yml)
- [orchestration/scripts/run_medallion_pipeline.py](../orchestration/scripts/run_medallion_pipeline.py)
- [databricks/workflows/medallion_job.json](../databricks/workflows/medallion_job.json)
- [databricks/notebooks/kafka_to_bronze.py](../databricks/notebooks/kafka_to_bronze.py)
- [databricks/notebooks/bronze_silver_gold.py](../databricks/notebooks/bronze_silver_gold.py)
- [databricks/notebooks/gold_to_snowflake.py](../databricks/notebooks/gold_to_snowflake.py)
- [databricks/notebooks/smoke_test_medallion.py](../databricks/notebooks/smoke_test_medallion.py)
- [infra/snowflake/sql/stored_procedures/sp_load_gold_to_snowflake.sql](../infra/snowflake/sql/stored_procedures/sp_load_gold_to_snowflake.sql)

## 5. Infrastructure Paths

Use separate Terraform states per platform:

```bash
cd infra/aws/terraform && terraform init && terraform plan
cd infra/azure/terraform && terraform init && terraform plan
cd infra/snowflake/terraform && terraform init && terraform plan
```

Operational assets:

- [infra/aws/terraform/main.tf](../infra/aws/terraform/main.tf)
- [infra/azure/terraform/main.tf](../infra/azure/terraform/main.tf)
- [infra/snowflake/terraform/main.tf](../infra/snowflake/terraform/main.tf)

## 6. CI and Deployment Paths

GitHub workflows:

- [terraform-validate.yml](../.github/workflows/terraform-validate.yml)
- [dbt-build.yml](../.github/workflows/dbt-build.yml)
- [deploy-databricks-workflow.yml](../.github/workflows/deploy-databricks-workflow.yml)

Secrets:

- Snowflake: SNOWFLAKE_ACCOUNT, SNOWFLAKE_USER, SNOWFLAKE_PASSWORD
- Snowflake optional: SNOWFLAKE_ROLE, SNOWFLAKE_WAREHOUSE, SNOWFLAKE_DATABASE, SNOWFLAKE_SCHEMA
- Databricks: DATABRICKS_HOST, DATABRICKS_TOKEN
- Databricks optional: DATABRICKS_WORKFLOW_JOB_ID

## Related Docs

- [Architecture Overview](architecture.md)
- [Runbook](runbook.md)
- [Medallion Pipeline Detail](medallion-pipeline.md)

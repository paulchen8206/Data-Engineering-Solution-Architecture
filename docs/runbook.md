# Runbook

Setup is centralized in [Architecture Quickstart](architecture-quickstart.md).

## 1. Terraform by Platform

Run each platform independently to isolate state:

- AWS: `cd infra/aws/terraform && terraform init && terraform plan`
- Azure: `cd infra/azure/terraform && terraform init && terraform plan`
- Snowflake: `cd infra/snowflake/terraform && terraform init && terraform plan`

## 2. End-to-End Medallion Orchestration

Run Kafka -> Databricks -> Snowflake -> dbt:

- `make medallion-run`

Optional partial run examples:

- `uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py --skip-producer`
- `uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py --skip-databricks --skip-snowflake`

## 3. CI Pipelines

For setup flow and CI details, see [Architecture Quickstart](architecture-quickstart.md) and [CI Workflows](ci-workflows.md).

## 4. Recommended Next Integrations

- Add CI for `terraform fmt -check`, `terraform validate`, and `dbt build`.
- Add schema registry and Kafka Connect for richer streaming pipelines.
- Add Unity Catalog and external locations for Databricks governance.

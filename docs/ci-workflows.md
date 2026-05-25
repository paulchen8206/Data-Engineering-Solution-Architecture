# CI Workflows

This page centralizes CI/CD workflow behavior, triggers, and required secrets.

## Workflows

- [Terraform Validate](../.github/workflows/terraform-validate.yml)
- [dbt Build](../.github/workflows/dbt-build.yml)
- [Deploy Databricks Workflow](../.github/workflows/deploy-databricks-workflow.yml)

## Trigger Scope

- Terraform Validate runs for Terraform changes under infra and on pushes to main.
- dbt Build runs for dbt changes and on pushes to main.
- Deploy Databricks Workflow runs for Databricks workflow/notebook changes and supports manual dispatch.

## Required Secrets

Snowflake secrets for dbt Build:

- SNOWFLAKE_ACCOUNT
- SNOWFLAKE_USER
- SNOWFLAKE_PASSWORD

Snowflake optional overrides:

- SNOWFLAKE_ROLE
- SNOWFLAKE_WAREHOUSE
- SNOWFLAKE_DATABASE
- SNOWFLAKE_SCHEMA

Databricks secrets for workflow deployment:

- DATABRICKS_HOST
- DATABRICKS_TOKEN

Databricks optional value:

- DATABRICKS_WORKFLOW_JOB_ID

## Related Docs

- [Architecture Quickstart](architecture-quickstart.md)
- [Runbook](runbook.md)
- [Medallion Pipeline Detail](medallion-pipeline.md)

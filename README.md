# Data Engineering Solution Architecture

An end-to-end starter project that includes the following stack:

- Snowflake
- AWS
- Azure
- Databricks
- dbt
- Kafka
- Fivetran

## Goals

- Provide a clear architecture skeleton for a modern data platform.
- Support streaming and batch ingestion patterns.
- Keep infrastructure definitions organized by platform.
- Enable analytics modeling with dbt.

## Repository Structure

- `infra/aws/terraform/`: AWS infrastructure starter code.
- `infra/azure/terraform/`: Azure infrastructure starter code.
- `infra/snowflake/terraform/`: Snowflake infrastructure starter code.
- `databricks/notebooks/`: Databricks notebook templates.
- `databricks/workflows/`: Databricks workflow job templates.
- `dbt/`: dbt project with staging and marts models.
- `kafka/`: Kafka local setup, topics, and sample producer/consumer scripts.
- `fivetran/`: Fivetran connector configuration templates.
- `orchestration/`: end-to-end medallion orchestration scripts.
- `docs/`: architecture and runbook docs.

## Quick Start

Setup and execution are centralized in one page:

- [Architecture Quickstart](docs/architecture-quickstart.md)

Operational day-2 procedures are in:

- [Runbook](docs/runbook.md)

## CI Pipelines

For setup flow and CI details, see [Architecture Quickstart](docs/architecture-quickstart.md) and [CI Workflows](docs/ci-workflows.md).

## Notes

- Terraform files are starter templates and should be adapted before deployment.
- `dbt/profiles.yml.example` should be copied to your local dbt profile location.
- Fivetran connectors are represented as declarative templates in YAML.
- Setup and operational paths are centralized in `docs/architecture-quickstart.md`.
- Medallion pipeline details are in `docs/medallion-pipeline.md`.
- dbt source freshness is defined in `dbt/models/sources.yml`.
- dbt BI lineage exposure is defined in `dbt/models/exposures.yml`.
- Python dependency management is uv-native via `pyproject.toml` and `uv.lock`.

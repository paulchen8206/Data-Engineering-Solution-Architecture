# Architecture Overview

This project combines cloud warehouse, lakehouse, orchestration, and streaming components.

## Components

- **Fivetran** ingests SaaS and database sources into Snowflake and/or cloud object storage.
- **Kafka** handles real-time event streaming.
- **Databricks** processes large-scale transformations and ML workloads.
- **dbt** provides analytics engineering models and tests (typically on Snowflake).
- **Snowflake** serves as the analytical warehouse.
- **AWS** hosts object storage, networking, and optional Kafka infrastructure (MSK).
- **Azure** hosts data lake and Databricks workspace integration.

## Logical Flow

```mermaid
flowchart LR
  A[Operational Sources] -->|Batch ELT| B[Fivetran]
  A -->|Streaming| C[Kafka]
  B --> D[Snowflake Raw]
  C --> E[Databricks Bronze]
  E --> F[Databricks Silver and Gold]
  F --> D
  D --> G[dbt Staging]
  G --> H[dbt Marts]
  H --> I[BI and AI Consumers]
```

## Deployment Notes

- Keep cloud infrastructure in separate Terraform states by platform.
- Use secrets managers for credentials and tokens.
- Enforce environment isolation (`dev`, `staging`, `prod`) across all platforms.

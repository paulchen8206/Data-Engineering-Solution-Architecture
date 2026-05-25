terraform {
  required_version = ">= 1.6.0"

  required_providers {
    snowflake = {
      source  = "Snowflake-Labs/snowflake"
      version = "~> 0.98"
    }
  }
}

provider "snowflake" {
  role = var.snowflake_role
}

resource "snowflake_warehouse" "analytics_wh" {
  name           = upper("${var.project_name}_${var.environment}_wh")
  warehouse_size = "XSMALL"
  auto_suspend   = 60
  auto_resume    = true
}

resource "snowflake_database" "analytics_db" {
  name = upper("${var.project_name}_${var.environment}_db")
}

resource "snowflake_schema" "staging" {
  database = snowflake_database.analytics_db.name
  name     = "STAGING"
}

resource "snowflake_schema" "marts" {
  database = snowflake_database.analytics_db.name
  name     = "MARTS"
}

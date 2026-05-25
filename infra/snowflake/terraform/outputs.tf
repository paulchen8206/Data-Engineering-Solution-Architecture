output "database_name" {
  value       = snowflake_database.analytics_db.name
  description = "Snowflake analytics database name"
}

output "warehouse_name" {
  value       = snowflake_warehouse.analytics_wh.name
  description = "Snowflake warehouse name"
}

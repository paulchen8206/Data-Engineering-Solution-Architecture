# Databricks notebook source
# Loads Gold Delta aggregates into Snowflake table.

gold_path = "dbfs:/mnt/lakehouse/gold/orders_daily"

sf_options = {
    "sfURL": "<account>.snowflakecomputing.com",
    "sfUser": "<user>",
    "sfPassword": "<password>",
    "sfDatabase": "ANALYTICS",
    "sfSchema": "PUBLIC",
    "sfWarehouse": "COMPUTE_WH",
    "sfRole": "SYSADMIN",
}

gold_df = spark.read.format("delta").load(gold_path)

(
    gold_df
    .write
    .format("snowflake")
    .options(**sf_options)
    .option("dbtable", "RAW_ORDERS_DAILY")
    .mode("overwrite")
    .save()
)

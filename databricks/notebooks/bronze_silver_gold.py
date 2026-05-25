# Databricks notebook source
# This template demonstrates a minimal Bronze -> Silver -> Gold flow.

from pyspark.sql import functions as F

# COMMAND ----------

raw_path = "dbfs:/mnt/lakehouse/bronze/orders"
silver_path = "dbfs:/mnt/lakehouse/silver/orders"
gold_path = "dbfs:/mnt/lakehouse/gold/orders_daily"

# COMMAND ----------

bronze_df = spark.read.format("json").load(raw_path)

silver_df = (
    bronze_df
    .withColumn("event_ts", F.to_timestamp("event_ts"))
    .withColumn("amount", F.col("amount").cast("double"))
    .dropDuplicates(["event_id"])
)

(
    silver_df
    .write
    .mode("overwrite")
    .format("delta")
    .save(silver_path)
)

# COMMAND ----------

gold_df = (
    silver_df
    .withColumn("order_date", F.to_date("event_ts"))
    .groupBy("order_date")
    .agg(
        F.count("*").alias("order_count"),
        F.sum("amount").alias("total_revenue"),
    )
)

(
    gold_df
    .write
    .mode("overwrite")
    .format("delta")
    .save(gold_path)
)

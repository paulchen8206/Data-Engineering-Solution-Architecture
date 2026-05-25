# Databricks notebook source
# Smoke test Bronze, Silver, and Gold counts after pipeline execution.

bronze_path = dbutils.widgets.get("bronze_path") if "dbutils" in locals() else "dbfs:/mnt/lakehouse/bronze/orders"
silver_path = dbutils.widgets.get("silver_path") if "dbutils" in locals() else "dbfs:/mnt/lakehouse/silver/orders"
gold_path = dbutils.widgets.get("gold_path") if "dbutils" in locals() else "dbfs:/mnt/lakehouse/gold/orders_daily"

bronze_count = spark.read.format("delta").load(bronze_path).count()
silver_count = spark.read.format("delta").load(silver_path).count()
gold_count = spark.read.format("delta").load(gold_path).count()

print(f"Bronze count={bronze_count}")
print(f"Silver count={silver_count}")
print(f"Gold count={gold_count}")

if bronze_count <= 0:
    raise ValueError("Smoke test failed: Bronze table has no records")

if silver_count <= 0:
    raise ValueError("Smoke test failed: Silver table has no records")

if gold_count <= 0:
    raise ValueError("Smoke test failed: Gold table has no records")

if bronze_count < silver_count:
    raise ValueError("Smoke test failed: Bronze count is lower than Silver count")

if silver_count < gold_count:
    raise ValueError("Smoke test failed: Silver count is lower than Gold count")

print("Smoke test passed.")

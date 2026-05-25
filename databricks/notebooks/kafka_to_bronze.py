# Databricks notebook source
# Streams Kafka order events into Bronze Delta storage.

from pyspark.sql import functions as F

# COMMAND ----------

kafka_bootstrap_servers = dbutils.widgets.get("kafka_bootstrap_servers") if "dbutils" in locals() else "localhost:9092"
kafka_topic = dbutils.widgets.get("kafka_topic") if "dbutils" in locals() else "orders.events.v1"
bronze_path = dbutils.widgets.get("bronze_path") if "dbutils" in locals() else "dbfs:/mnt/lakehouse/bronze/orders"
checkpoint_path = f"{bronze_path}_checkpoint"

# COMMAND ----------

raw_stream_df = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", kafka_bootstrap_servers)
    .option("subscribe", kafka_topic)
    .option("startingOffsets", "latest")
    .load()
)

parsed_df = (
    raw_stream_df
    .selectExpr("CAST(value AS STRING) AS raw_value", "timestamp AS kafka_ts")
    .withColumn("ingested_at", F.current_timestamp())
)

query = (
    parsed_df
    .writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", checkpoint_path)
    .start(bronze_path)
)

query.awaitTermination(120)
query.stop()

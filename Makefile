SHELL := /bin/bash

-include .env
export

.PHONY: help up down sync kafka-topic-create kafka-produce kafka-consume dbt-build medallion-run

help:
	@echo "Available targets:"
	@echo "  make sync               # Install/update dependencies with uv"
	@echo "  make up                 # Start local Kafka stack"
	@echo "  make down               # Stop local Kafka stack"
	@echo "  make kafka-topic-create # Create Kafka topic"
	@echo "  make kafka-produce      # Produce sample Kafka events"
	@echo "  make kafka-consume      # Consume sample Kafka events"
	@echo "  make dbt-build          # Run dbt deps/freshness/build"
	@echo "  make medallion-run      # Run end-to-end orchestration"

up:
	docker compose up -d

down:
	docker compose down

sync:
	uv sync --extra dbt

kafka-topic-create:
	docker exec kafka kafka-topics --bootstrap-server kafka:29092 --create --if-not-exists --topic $${KAFKA_TOPIC} --partitions 3 --replication-factor 1

kafka-produce:
	uv run python kafka/scripts/producer.py

kafka-consume:
	uv run python kafka/scripts/consumer.py

dbt-build:
	uv run --extra dbt dbt deps --project-dir dbt
	uv run --extra dbt dbt source freshness --project-dir dbt
	uv run --extra dbt dbt build --project-dir dbt

medallion-run:
	uv run --extra dbt python orchestration/scripts/run_medallion_pipeline.py

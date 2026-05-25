import json
import os
import time
from datetime import datetime, timezone

from dotenv import load_dotenv
from kafka import KafkaProducer


load_dotenv()

bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
topic = os.getenv("KAFKA_TOPIC", "orders.events.v1")

producer = KafkaProducer(
    bootstrap_servers=bootstrap_servers,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)


def build_event(idx: int) -> dict:
    return {
        "event_id": f"evt-{idx}",
        "order_id": f"ord-{1000 + idx}",
        "customer_id": f"cust-{200 + idx}",
        "amount": round(50 + idx * 3.14, 2),
        "currency": "USD",
        "event_ts": datetime.now(timezone.utc).isoformat(),
        "source": "kafka-demo-producer",
    }


if __name__ == "__main__":
    for i in range(10):
        payload = build_event(i)
        producer.send(topic, payload)
        print(f"Published: {payload}")
        time.sleep(1)

    producer.flush()
    print("Done producing events.")

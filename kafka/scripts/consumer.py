import json
import os

from dotenv import load_dotenv
from kafka import KafkaConsumer


load_dotenv()

bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
topic = os.getenv("KAFKA_TOPIC", "orders.events.v1")

consumer = KafkaConsumer(
    topic,
    bootstrap_servers=bootstrap_servers,
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    group_id="orders-analytics-consumer",
)

if __name__ == "__main__":
    print(f"Listening to topic: {topic}")
    for msg in consumer:
        print(f"Partition={msg.partition} Offset={msg.offset} Value={msg.value}")

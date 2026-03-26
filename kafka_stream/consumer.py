import os
import json
from kafka import KafkaConsumer

class ActivityConsumer:
    def __init__(self, group_id="recsys_group"):
        self.kafka_broker = os.getenv("KAFKA_BROKER", "localhost:9092")
        self.topic = os.getenv("KAFKA_TOPIC", "user_activity_stream")
        
        # Initialize consumer
        try:
            self.consumer = KafkaConsumer(
                self.topic,
                bootstrap_servers=[self.kafka_broker],
                auto_offset_reset="earliest",
                enable_auto_commit=True,
                group_id=group_id,
                value_deserializer=lambda x: json.loads(x.decode("utf-8"))
            )
            print(f"Connected to Kafka Broker at {self.kafka_broker}, listening to {self.topic}")
        except Exception as e:
            print(f"Failed to connect to Kafka: {e}")
            self.consumer = None

    def consume_events(self):
        if self.consumer:
            for message in self.consumer:
                yield message.value

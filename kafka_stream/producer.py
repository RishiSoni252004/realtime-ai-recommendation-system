import os
import json
from kafka import KafkaProducer

class ActivityProducer:
    def __init__(self):
        self.kafka_broker = os.getenv("KAFKA_BROKER", "localhost:9092")
        self.topic = os.getenv("KAFKA_TOPIC", "user_activity_stream")
        
        # Initialize producer
        try:
            self.producer = KafkaProducer(
                bootstrap_servers=[self.kafka_broker],
                value_serializer=lambda v: json.dumps(v).encode("utf-8")
            )
            print(f"Connected to Kafka Broker at {self.kafka_broker}")
        except Exception as e:
            print(f"Failed to connect to Kafka: {e}")
            self.producer = None

    def send_event(self, event_data: dict):
        if self.producer:
            self.producer.send(self.topic, event_data)
            self.producer.flush()

activity_producer = ActivityProducer()

import time
from recommendation_engine.model import HybridRecommender
from kafka_stream.consumer import ActivityConsumer

def run_worker():
    print("Initializing Recommendation Engine...")
    recommender = HybridRecommender()
    
    print("Starting Kafka Consumer...")
    consumer = ActivityConsumer()
    
    print("Listening for new events...")
    for event in consumer.consume_events():
        print(f"Received event: {event}")
        try:
            recommender.process_new_event(event)
        except Exception as e:
            print(f"Error processing event: {e}")

if __name__ == "__main__":
    # Wait for other services to be healthy
    time.sleep(10)
    run_worker()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

from database.mongo_client import db_client
from database.redis_client import redis_client
from kafka_stream.producer import activity_producer

app = FastAPI(title="Recommendation System API")

class UserEvent(BaseModel):
    user_id: str
    item_id: str
    action_type: str  # click, view, purchase

@app.post("/event")
async def receive_event(event: UserEvent):
    event_data = event.model_dump()
    event_data["timestamp"] = time.time()
    
    # Send to Kafka
    activity_producer.send_event(event_data)
    
    # Also log to MongoDB for persistence
    db_client.insert_interactions([event_data])
    
    return {"status": "success", "message": "Event received and queued"}

@app.get("/recommendations/{user_id}")
async def get_recommendations(user_id: str):
    # Fetch from Redis
    recs = redis_client.get_recommendations(user_id)
    if not recs:
        return {"user_id": user_id, "recommendations": []}
    
    return {"user_id": user_id, "recommendations": recs}

@app.get("/items")
async def get_items():
    items = db_client.get_all_items()
    return {"items": items}

@app.get("/users")
async def get_users():
    users = db_client.get_all_users()
    return {"users": users}

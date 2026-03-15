from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time

from database.mongo_client import db_client
from database.redis_client import redis_client
from kafka_stream.producer import activity_producer

app = FastAPI(title="CommunityPick — Recommendation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins, you can restrict to ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Data Models ──────────────────────────────────────────────────────────────
class UserEvent(BaseModel):
    user_id: str
    item_id: str
    action_type: str  # click, view, purchase


# ─── Endpoints ────────────────────────────────────────────────────────────────

@app.post("/event")
async def receive_event(event: UserEvent):
    """
    Receives a user interaction event (view/click/purchase),
    pushes it into the Kafka streaming pipeline for real-time processing,
    and also logs it to MongoDB for historical records.
    """
    event_data = event.model_dump()
    event_data["timestamp"] = time.time()

    # Stream to Kafka for real-time recommendation update
    activity_producer.send_event(event_data)

    # Persist to MongoDB for historical analysis
    db_client.insert_interactions([event_data])

    return {"status": "success", "message": "Event received and queued"}


@app.get("/recommendations/{user_id}")
async def get_recommendations(user_id: str):
    """
    Fetches pre-computed top-5 recommendations from Redis cache.
    The recommendation engine continuously updates these via Kafka consumer.
    """
    recs = redis_client.get_recommendations(user_id)
    if not recs:
        return {"user_id": user_id, "recommendations": []}
    return {"user_id": user_id, "recommendations": recs}


@app.get("/items")
async def get_items():
    """Returns the full product catalog from MongoDB."""
    items = db_client.get_all_items()
    return {"items": items}


@app.get("/items/{item_id}")
async def get_item(item_id: str):
    """Returns a single product's details."""
    item = db_client.get_item(item_id)
    if item:
        item.pop("_id", None)
        return item
    raise HTTPException(status_code=404, detail="Item not found")


@app.get("/users")
async def get_users():
    """Returns all community member profiles."""
    users = db_client.get_all_users()
    return {"users": users}


@app.get("/users/{user_id}/history")
async def get_user_history(user_id: str):
    """Returns a user's recent interaction history."""
    interactions = db_client.get_all_interactions()
    user_interactions = [i for i in interactions if i.get("user_id") == user_id]
    # Sort by timestamp descending and return last 10
    user_interactions.sort(key=lambda x: x.get("timestamp", 0), reverse=True)
    return {"history": user_interactions[:10]}

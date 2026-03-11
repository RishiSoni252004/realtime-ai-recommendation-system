import os
import json
import redis

class RedisClient:
    def __init__(self):
        self.redis_host = os.getenv("REDIS_HOST", "localhost")
        self.redis_port = int(os.getenv("REDIS_PORT", 6379))
        self.r = redis.Redis(host=self.redis_host, port=self.redis_port, decode_responses=True)

    def set_recommendations(self, user_id, recommendations: list):
        """
        Stores top 5 recommendations for a user.
        """
        self.r.set(f"recs:{user_id}", json.dumps(recommendations))

    def get_recommendations(self, user_id):
        """
        Retrieves top 5 recommendations for a user.
        """
        data = self.r.get(f"recs:{user_id}")
        if data:
            return json.loads(data)
        return []

redis_client = RedisClient()

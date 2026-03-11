import os
from pymongo import MongoClient

class MongoDBClient:
    def __init__(self):
        # Fallback to localhost if not in docker
        self.mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        self.client = MongoClient(self.mongo_uri)
        self.db = self.client["recsys_db"]
        self.users_collection = self.db["users"]
        self.items_collection = self.db["items"]
        self.interactions_collection = self.db["interactions"]

    def insert_users(self, users):
        if users:
            self.users_collection.insert_many(users)

    def insert_items(self, items):
        if items:
            self.items_collection.insert_many(items)

    def insert_interactions(self, interactions):
        if interactions:
            self.interactions_collection.insert_many(interactions)

    def get_user(self, user_id):
        return self.users_collection.find_one({"user_id": user_id})

    def get_all_users(self):
        return list(self.users_collection.find({}, {"_id": 0}))

    def get_item(self, item_id):
        return self.items_collection.find_one({"item_id": item_id})

    def get_all_items(self):
        return list(self.items_collection.find({}, {"_id": 0}))

    def get_all_interactions(self):
        return list(self.interactions_collection.find({}, {"_id": 0}))

    def clear_db(self):
        self.users_collection.delete_many({})
        self.items_collection.delete_many({})
        self.interactions_collection.delete_many({})

db_client = MongoDBClient()

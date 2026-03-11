import time
import random
from faker import Faker
from mongo_client import db_client

fake = Faker()

def generate_data(num_users=50, num_items=100, num_interactions=500):
    print("Clearing database...")
    db_client.clear_db()

    print(f"Generating {num_users} users...")
    users = []
    for _ in range(num_users):
        users.append({
            "user_id": fake.uuid4(),
            "name": fake.name(),
            "age": random.randint(18, 65),
            "location": fake.city()
        })
    db_client.insert_users(users)
    user_ids = [u["user_id"] for u in users]

    print(f"Generating {num_items} items...")
    categories = ["Electronics", "Books", "Clothing", "Home & Kitchen", "Sports", "Toys"]
    items = []
    for _ in range(num_items):
        items.append({
            "item_id": fake.uuid4(),
            "title": fake.catch_phrase(),
            "category": random.choice(categories),
            "rating": round(random.uniform(1.0, 5.0), 1),
            "price": round(random.uniform(5.0, 500.0), 2)
        })
    db_client.insert_items(items)
    item_ids = [i["item_id"] for i in items]

    print(f"Generating {num_interactions} interactions...")
    actions = ["view", "click", "purchase"]
    weights = [0.6, 0.3, 0.1]
    interactions = []
    for _ in range(num_interactions):
        interactions.append({
            "user_id": random.choice(user_ids),
            "item_id": random.choice(item_ids),
            "action_type": random.choices(actions, weights=weights)[0],
            "timestamp": time.time() - random.randint(0, 30 * 24 * 3600)  # Past 30 days
        })
    db_client.insert_interactions(interactions)

    print("Data generation complete.")

if __name__ == "__main__":
    generate_data()

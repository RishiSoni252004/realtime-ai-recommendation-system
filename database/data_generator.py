import time
import random
from mongo_client import db_client

def generate_data():
    print("Clearing database...")
    db_client.clear_db()

    # ─── Named Users with distinct profiles ──────────────────────────────────
    print("Generating users...")
    users = [
        {"user_id": "user_001", "name": "Aarav Sharma", "age": 24, "location": "Mumbai", "avatar": "👨‍💻"},
        {"user_id": "user_002", "name": "Priya Patel", "age": 28, "location": "Bangalore", "avatar": "👩‍🎨"},
        {"user_id": "user_003", "name": "Rahul Verma", "age": 32, "location": "Delhi", "avatar": "👨‍🔧"},
        {"user_id": "user_004", "name": "Sneha Reddy", "age": 22, "location": "Hyderabad", "avatar": "👩‍🎓"},
        {"user_id": "user_005", "name": "Vikram Singh", "age": 35, "location": "Pune", "avatar": "👨‍💼"},
        {"user_id": "user_006", "name": "Ananya Gupta", "age": 27, "location": "Chennai", "avatar": "👩‍⚕️"},
        {"user_id": "user_007", "name": "Rohit Kumar", "age": 30, "location": "Kolkata", "avatar": "👨‍🏫"},
        {"user_id": "user_008", "name": "Meera Joshi", "age": 26, "location": "Jaipur", "avatar": "👩‍🍳"},
    ]
    db_client.insert_users(users)

    # ─── Realistic E-Commerce Items ──────────────────────────────────────────
    print("Generating items...")
    items = [
        # Electronics
        {"item_id": "item_001", "title": "MacBook Air M3", "category": "Electronics", "rating": 4.8, "price": 114900, "image": "💻", "description": "Apple MacBook Air with M3 chip, 8GB RAM, 256GB SSD"},
        {"item_id": "item_002", "title": "iPhone 15 Pro", "category": "Electronics", "rating": 4.7, "price": 134900, "image": "📱", "description": "6.1-inch Super Retina XDR, A17 Pro chip, 48MP camera"},
        {"item_id": "item_003", "title": "Sony WH-1000XM5", "category": "Electronics", "rating": 4.6, "price": 29990, "image": "🎧", "description": "Industry-leading noise cancellation headphones"},
        {"item_id": "item_004", "title": "Samsung Galaxy S24", "category": "Electronics", "rating": 4.5, "price": 79999, "image": "📱", "description": "AI-powered smartphone with 200MP camera"},
        {"item_id": "item_005", "title": "iPad Pro 12.9\"", "category": "Electronics", "rating": 4.7, "price": 112900, "image": "📲", "description": "M2 chip, Liquid Retina XDR display, Apple Pencil support"},
        {"item_id": "item_006", "title": "AirPods Pro 2", "category": "Electronics", "rating": 4.6, "price": 24900, "image": "🎵", "description": "Active noise cancellation, Adaptive Transparency"},
        {"item_id": "item_007", "title": "Dell XPS 15", "category": "Electronics", "rating": 4.4, "price": 149990, "image": "💻", "description": "Intel i7, 16GB RAM, 512GB SSD, OLED display"},
        {"item_id": "item_008", "title": "JBL Charge 5", "category": "Electronics", "rating": 4.5, "price": 15999, "image": "🔊", "description": "Portable Bluetooth speaker, 20-hour playtime"},

        # Fashion
        {"item_id": "item_009", "title": "Nike Air Max 270", "category": "Fashion", "rating": 4.4, "price": 12995, "image": "👟", "description": "Comfortable running shoes with Air Max cushioning"},
        {"item_id": "item_010", "title": "Levi's 501 Jeans", "category": "Fashion", "rating": 4.3, "price": 4599, "image": "👖", "description": "Original fit button-fly straight leg jeans"},
        {"item_id": "item_011", "title": "Ray-Ban Aviator", "category": "Fashion", "rating": 4.5, "price": 8490, "image": "🕶️", "description": "Classic aviator sunglasses with gradient lenses"},
        {"item_id": "item_012", "title": "Tommy Hilfiger Polo", "category": "Fashion", "rating": 4.2, "price": 3499, "image": "👕", "description": "Classic fit cotton polo shirt"},
        {"item_id": "item_013", "title": "Adidas Ultraboost", "category": "Fashion", "rating": 4.6, "price": 16999, "image": "👟", "description": "Responsive Boost midsole for energy return"},
        {"item_id": "item_014", "title": "Fossil Gen 6 Watch", "category": "Fashion", "rating": 4.1, "price": 22995, "image": "⌚", "description": "Smartwatch with SpO2, heart rate, Wear OS"},

        # Books
        {"item_id": "item_015", "title": "Atomic Habits", "category": "Books", "rating": 4.8, "price": 499, "image": "📕", "description": "By James Clear — Build good habits, break bad ones"},
        {"item_id": "item_016", "title": "The Psychology of Money", "category": "Books", "rating": 4.7, "price": 399, "image": "📗", "description": "By Morgan Housel — Timeless lessons on wealth"},
        {"item_id": "item_017", "title": "Sapiens", "category": "Books", "rating": 4.6, "price": 549, "image": "📘", "description": "By Yuval Noah Harari — A brief history of humankind"},
        {"item_id": "item_018", "title": "Think and Grow Rich", "category": "Books", "rating": 4.4, "price": 299, "image": "📙", "description": "By Napoleon Hill — Classic self-help masterpiece"},
        {"item_id": "item_019", "title": "Deep Work", "category": "Books", "rating": 4.5, "price": 449, "image": "📕", "description": "By Cal Newport — Rules for focused success"},

        # Home & Kitchen
        {"item_id": "item_020", "title": "Instant Pot Duo 7-in-1", "category": "Home & Kitchen", "rating": 4.6, "price": 8999, "image": "🍳", "description": "Pressure cooker, slow cooker, rice cooker & more"},
        {"item_id": "item_021", "title": "Dyson V15 Detect", "category": "Home & Kitchen", "rating": 4.5, "price": 62900, "image": "🧹", "description": "Cordless vacuum with laser dust detection"},
        {"item_id": "item_022", "title": "Philips Air Fryer XL", "category": "Home & Kitchen", "rating": 4.4, "price": 12999, "image": "🍟", "description": "Rapid Air technology for healthy frying"},
        {"item_id": "item_023", "title": "Prestige Induction Cooktop", "category": "Home & Kitchen", "rating": 4.3, "price": 2999, "image": "🔥", "description": "1600W with auto voltage regulator"},
        {"item_id": "item_024", "title": "Milton Thermosteel Flask", "category": "Home & Kitchen", "rating": 4.2, "price": 899, "image": "🧴", "description": "1-litre, keeps hot/cold for 24 hours"},

        # Sports & Fitness
        {"item_id": "item_025", "title": "Fitbit Charge 6", "category": "Sports & Fitness", "rating": 4.4, "price": 14999, "image": "⌚", "description": "Advanced health & fitness tracker with GPS"},
        {"item_id": "item_026", "title": "Yoga Mat Premium", "category": "Sports & Fitness", "rating": 4.3, "price": 1499, "image": "🧘", "description": "6mm thick, anti-slip, eco-friendly material"},
        {"item_id": "item_027", "title": "Resistance Bands Set", "category": "Sports & Fitness", "rating": 4.5, "price": 999, "image": "💪", "description": "5 different resistance levels for home workout"},
        {"item_id": "item_028", "title": "Protein Shaker Bottle", "category": "Sports & Fitness", "rating": 4.2, "price": 399, "image": "🥤", "description": "700ml leak-proof with mixing ball"},
        {"item_id": "item_029", "title": "Badminton Racket Pro", "category": "Sports & Fitness", "rating": 4.4, "price": 2999, "image": "🏸", "description": "Lightweight graphite frame, tournament grade"},

        # Gaming
        {"item_id": "item_030", "title": "PS5 Console", "category": "Gaming", "rating": 4.9, "price": 49990, "image": "🎮", "description": "PlayStation 5 with DualSense controller"},
        {"item_id": "item_031", "title": "Nintendo Switch OLED", "category": "Gaming", "rating": 4.7, "price": 34999, "image": "🕹️", "description": "7-inch OLED screen, enhanced audio"},
        {"item_id": "item_032", "title": "Logitech G Pro X", "category": "Gaming", "rating": 4.5, "price": 12995, "image": "🎧", "description": "Pro-grade gaming headset with Blue VO!CE"},
        {"item_id": "item_033", "title": "Razer DeathAdder V3", "category": "Gaming", "rating": 4.6, "price": 6999, "image": "🖱️", "description": "Ergonomic esports gaming mouse, 30K DPI"},
        {"item_id": "item_034", "title": "SteelSeries Keyboard", "category": "Gaming", "rating": 4.4, "price": 14999, "image": "⌨️", "description": "Mechanical gaming keyboard, per-key RGB"},
        {"item_id": "item_035", "title": "Gaming Chair Pro", "category": "Gaming", "rating": 4.3, "price": 24999, "image": "🪑", "description": "Ergonomic racing-style with lumbar support"},
    ]
    db_client.insert_items(items)

    item_ids = [i["item_id"] for i in items]

    # ─── Pre-seeded interactions to give each user a distinct taste ───────────
    print("Generating targeted interactions...")

    # Aarav loves Electronics & Gaming
    interactions = []
    for item_id in ["item_001", "item_002", "item_005", "item_030", "item_033"]:
        interactions.append({"user_id": "user_001", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_001", "item_id": item_id, "action_type": "view", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Priya loves Fashion & Books
    for item_id in ["item_009", "item_011", "item_013", "item_015", "item_016"]:
        interactions.append({"user_id": "user_002", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_002", "item_id": item_id, "action_type": "click", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Rahul loves Home & Kitchen and Sports
    for item_id in ["item_020", "item_021", "item_025", "item_027", "item_029"]:
        interactions.append({"user_id": "user_003", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_003", "item_id": item_id, "action_type": "view", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Sneha loves Books & Electronics
    for item_id in ["item_015", "item_017", "item_019", "item_003", "item_006"]:
        interactions.append({"user_id": "user_004", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_004", "item_id": item_id, "action_type": "click", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Vikram loves Gaming & Electronics
    for item_id in ["item_030", "item_031", "item_032", "item_007", "item_004"]:
        interactions.append({"user_id": "user_005", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_005", "item_id": item_id, "action_type": "view", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Ananya loves Fashion & Sports
    for item_id in ["item_009", "item_010", "item_012", "item_026", "item_028"]:
        interactions.append({"user_id": "user_006", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_006", "item_id": item_id, "action_type": "click", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Rohit loves Books & Home
    for item_id in ["item_016", "item_018", "item_022", "item_023", "item_024"]:
        interactions.append({"user_id": "user_007", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_007", "item_id": item_id, "action_type": "view", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Meera loves Home & Kitchen and Gaming
    for item_id in ["item_020", "item_022", "item_023", "item_031", "item_035"]:
        interactions.append({"user_id": "user_008", "item_id": item_id, "action_type": "purchase", "timestamp": time.time() - random.randint(0, 86400*7)})
        interactions.append({"user_id": "user_008", "item_id": item_id, "action_type": "click", "timestamp": time.time() - random.randint(0, 86400*14)})

    # Also add some random cross-browsing interactions
    actions = ["view", "click", "purchase"]
    weights = [0.6, 0.3, 0.1]
    for _ in range(200):
        interactions.append({
            "user_id": random.choice([u["user_id"] for u in users]),
            "item_id": random.choice(item_ids),
            "action_type": random.choices(actions, weights=weights)[0],
            "timestamp": time.time() - random.randint(0, 30 * 24 * 3600)
        })

    db_client.insert_interactions(interactions)
    print(f"Generated {len(interactions)} interactions. Data generation complete.")

if __name__ == "__main__":
    generate_data()

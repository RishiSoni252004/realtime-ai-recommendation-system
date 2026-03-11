import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import time
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Real-Time Recommendations", layout="wide")
st.title("🎬 Real-Time AI-Powered Recommendation System")

@st.cache_data(ttl=60)
def fetch_users():
    try:
        response = requests.get(f"{API_URL}/users")
        if response.status_code == 200:
            return response.json().get("users", [])
    except Exception as e:
        st.error(f"Error fetching users: {e}")
    return []

@st.cache_data(ttl=60)
def fetch_items():
    try:
        response = requests.get(f"{API_URL}/items")
        if response.status_code == 200:
            return response.json().get("items", [])
    except Exception as e:
        st.error(f"Error fetching items: {e}")
    return []

def fetch_recommendations(user_id):
    try:
        response = requests.get(f"{API_URL}/recommendations/{user_id}")
        if response.status_code == 200:
            return response.json().get("recommendations", [])
    except Exception as e:
        st.error(f"Error fetching recommendations: {e}")
    return []

def send_event(user_id, item_id, action_type):
    payload = {
        "user_id": user_id,
        "item_id": item_id,
        "action_type": action_type
    }
    try:
        response = requests.post(f"{API_URL}/event", json=payload)
        if response.status_code == 200:
            st.toast(f"Event '{action_type}' sent successfully!")
            # Use query params or simple sleep to allow background worker to process
            time.sleep(1.5)
            st.rerun()
    except Exception as e:
        st.error(f"Error sending event: {e}")

users = fetch_users()
items = fetch_items()

if not users or not items:
    st.warning("Data not loaded yet. Is the backend and data generator running?")
    st.stop()

# Layout
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("👤 Select User")
    user_options = {u["name"]: u["user_id"] for u in users}
    selected_user_name = st.selectbox("Active User", options=list(user_options.keys()))
    selected_user_id = user_options[selected_user_name]
    
    st.divider()
    
    st.subheader("🛍️ Simulate Activity")
    item_options = {i["title"]: i["item_id"] for i in items}
    selected_item_name = st.selectbox("Select Item to Interact With", options=list(item_options.keys()))
    selected_item_id = item_options[selected_item_name]
    
    action_type = st.radio("Action Type", ["view", "click", "purchase"])
    
    if st.button("Send Interaction Event", type="primary"):
        send_event(selected_user_id, selected_item_id, action_type)

with col2:
    st.subheader(f"✨ Recommended for {selected_user_name}")
    recommendations = fetch_recommendations(selected_user_id)
    
    if recommendations:
        cols = st.columns(min(len(recommendations), 5))
        for i, rec in enumerate(recommendations[:5]):
            with cols[i]:
                st.info(rec.get("title", "Unknown"))
                st.caption(rec.get("category", ""))
                st.write(f"⭐ {rec.get('rating', 'N/A')}")
    else:
        st.write("No recommendations available yet. Try generating some activity!")

st.divider()

st.subheader("📊 Popular Items Overview")
items_df = pd.DataFrame(items)
if not items_df.empty:
    fig = px.bar(
        items_df.head(20), 
        x="title", y="rating", color="category",
        title="Top 20 Items by Base Rating"
    )
    st.plotly_chart(fig, use_container_width=True)

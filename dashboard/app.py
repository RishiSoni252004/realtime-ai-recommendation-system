import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import time
import os

# ─── Configuration ───────────────────────────────────────────────────────────
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="ShopSmart — AI Recommendations",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS — E-Commerce Theme ──────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="st-"] { font-family: 'Inter', sans-serif; }

    /* Hide streamlit chrome */
    #MainMenu, footer, header { visibility: hidden; }

    /* Top nav bar */
    .topbar {
        background: linear-gradient(135deg, #131921 0%, #232f3e 100%);
        border-radius: 0 0 16px 16px;
        padding: 1rem 2rem;
        margin: -1rem -1rem 1.5rem -1rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        color: white;
    }
    .topbar-brand {
        font-size: 1.6rem;
        font-weight: 900;
        letter-spacing: -0.5px;
    }
    .topbar-brand span { color: #febd69; }
    .topbar-tagline {
        font-size: 0.8rem;
        opacity: 0.7;
        margin-top: 2px;
    }

    /* User profile pill */
    .user-pill {
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 30px;
        padding: 0.5rem 1.2rem;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        margin: 0.5rem 0;
    }
    .user-pill-name {
        font-weight: 700;
        font-size: 0.95rem;
    }
    .user-pill-meta {
        font-size: 0.75rem;
        opacity: 0.6;
    }

    /* Section headings */
    .section-title {
        font-size: 1.25rem;
        font-weight: 800;
        color: #0f1111;
        margin: 1.5rem 0 0.8rem 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .section-title .accent {
        color: #e47911;
    }

    /* Product Card */
    .product-card {
        background: white;
        border: 1px solid #e3e6e6;
        border-radius: 12px;
        padding: 1rem;
        transition: all 0.25s ease;
        cursor: pointer;
        height: 100%;
    }
    .product-card:hover {
        box-shadow: 0 4px 20px rgba(0,0,0,0.12);
        transform: translateY(-3px);
        border-color: #febd69;
    }
    .product-icon {
        font-size: 2.8rem;
        text-align: center;
        padding: 1rem 0;
        background: #f7f8fa;
        border-radius: 8px;
        margin-bottom: 0.8rem;
    }
    .product-title {
        font-size: 0.9rem;
        font-weight: 600;
        color: #0f1111;
        margin: 0 0 4px 0;
        line-height: 1.3;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
    }
    .product-title:hover { color: #c7511f; }
    .product-price {
        font-size: 1.15rem;
        font-weight: 800;
        color: #0f1111;
        margin: 4px 0;
    }
    .product-price .symbol { font-size: 0.8rem; font-weight: 600; }
    .product-rating {
        font-size: 0.8rem;
        color: #e47911;
        font-weight: 600;
    }
    .product-category-tag {
        display: inline-block;
        background: #f0f2f2;
        color: #565959;
        font-size: 0.65rem;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 4px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 4px;
    }
    .product-desc {
        font-size: 0.75rem;
        color: #565959;
        margin-top: 6px;
        line-height: 1.4;
    }

    /* Detail Panel */
    .detail-panel {
        background: white;
        border: 1px solid #e3e6e6;
        border-radius: 14px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    .detail-title {
        font-size: 1.5rem;
        font-weight: 800;
        color: #0f1111;
        margin: 0 0 0.3rem 0;
    }
    .detail-price {
        font-size: 1.8rem;
        font-weight: 900;
        color: #b12704;
    }
    .detail-price .small { font-size: 1rem; }

    /* Action buttons */
    .action-btn-row {
        display: flex;
        gap: 8px;
        margin-top: 1rem;
    }

    /* Deal badge */
    .deal-badge {
        display: inline-block;
        background: #cc0c39;
        color: white;
        font-size: 0.7rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 4px;
        text-transform: uppercase;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #131921 0%, #232f3e 100%);
    }
    [data-testid="stSidebar"] * {
        color: #e0e0e0 !important;
    }
    [data-testid="stSidebar"] .stSelectbox label {
        color: #febd69 !important;
        font-weight: 700 !important;
        font-size: 0.85rem !important;
    }

    /* Buttons */
    .stButton > button[kind="primary"] {
        background: linear-gradient(180deg, #f7dfa5 0%, #f0c14b 100%) !important;
        color: #111 !important;
        border: 1px solid #a88734 !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(180deg, #f5d78e 0%, #ddb347 100%) !important;
    }
    .stButton > button[kind="secondary"] {
        background: linear-gradient(180deg, #f9f9f9 0%, #e7e9ec 100%) !important;
        color: #111 !important;
        border: 1px solid #adb1b8 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    /* History item */
    .history-item {
        background: #f7f8fa;
        border-left: 3px solid #febd69;
        border-radius: 0 8px 8px 0;
        padding: 0.5rem 0.8rem;
        margin-bottom: 0.4rem;
        font-size: 0.8rem;
    }
    .history-action {
        display: inline-block;
        padding: 1px 6px;
        border-radius: 4px;
        font-size: 0.65rem;
        font-weight: 700;
        text-transform: uppercase;
    }
    .action-view { background: #e3f2fd; color: #1565c0; }
    .action-click { background: #fff3e0; color: #e65100; }
    .action-purchase { background: #e8f5e9; color: #2e7d32; }

    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem 0 1rem 0;
        color: white;
        background: linear-gradient(135deg, #131921, #232f3e);
        border-radius: 16px;
        margin-top: 2rem;
        font-size: 0.8rem;
    }
    .footer a { color: #febd69; }
</style>
""", unsafe_allow_html=True)


# ─── Data Fetching ───────────────────────────────────────────────────────────
@st.cache_data(ttl=60)
def fetch_users():
    try:
        return requests.get(f"{API_URL}/users", timeout=5).json().get("users", [])
    except Exception:
        return []

@st.cache_data(ttl=60)
def fetch_items():
    try:
        return requests.get(f"{API_URL}/items", timeout=5).json().get("items", [])
    except Exception:
        return []

def fetch_recommendations(user_id):
    try:
        return requests.get(f"{API_URL}/recommendations/{user_id}", timeout=5).json().get("recommendations", [])
    except Exception:
        return []

def fetch_history(user_id):
    try:
        return requests.get(f"{API_URL}/users/{user_id}/history", timeout=5).json().get("history", [])
    except Exception:
        return []

def send_event(user_id, item_id, action_type):
    payload = {"user_id": user_id, "item_id": item_id, "action_type": action_type}
    try:
        res = requests.post(f"{API_URL}/event", json=payload, timeout=5)
        if res.status_code == 200:
            icon_map = {"view": "👁️", "click": "👆", "purchase": "🛒"}
            st.toast(f"{icon_map.get(action_type, '✅')} {action_type.capitalize()} recorded!", icon="✅")
            time.sleep(1.5)
            st.rerun()
    except Exception as e:
        st.error(f"Connection error: {e}")


# ─── Load Data ───────────────────────────────────────────────────────────────
users = fetch_users()
items = fetch_items()

if not users or not items:
    st.warning("⏳ Backend is loading. Please refresh in a few seconds...")
    st.stop()

items_df = pd.DataFrame(items)
items_lookup = {i["item_id"]: i for i in items}


# ─── Session State ───────────────────────────────────────────────────────────
if "selected_product" not in st.session_state:
    st.session_state.selected_product = None


# ─── Sidebar: User Selection ─────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:0.5rem 0 0.3rem 0;">
        <span style="font-size:1.7rem; font-weight:900;">🛒 Shop<span style="color:#febd69;">Smart</span></span>
        <p style="font-size:0.75rem; opacity:0.6; margin:2px 0 0 0;">AI-Powered Recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    st.markdown("### 👤 Switch User")
    user_map = {f"{u.get('avatar', '👤')} {u['name']}": u for u in users}
    selected_label = st.selectbox("Active Profile", list(user_map.keys()), label_visibility="collapsed")
    selected_user = user_map[selected_label]
    uid = selected_user["user_id"]

    st.markdown(f"""
    <div class="user-pill">
        <span style="font-size:1.5rem;">{selected_user.get('avatar', '👤')}</span>
        <div>
            <div class="user-pill-name">{selected_user['name']}</div>
            <div class="user-pill-meta">📍 {selected_user.get('location', '')} · Age {selected_user.get('age', '?')}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Browsing history
    st.markdown("### 🕐 Recent Activity")
    history = fetch_history(uid)
    if history:
        for h in history[:5]:
            item_title = items_lookup.get(h.get("item_id"), {}).get("title", "Unknown Item")
            action = h.get("action_type", "view")
            css_class = f"action-{action}"
            st.markdown(f"""
            <div class="history-item">
                <span class="history-action {css_class}">{action}</span>
                &nbsp;{item_title}
            </div>
            """, unsafe_allow_html=True)
    else:
        st.caption("No activity yet. Start browsing!")

    st.markdown("---")
    st.markdown("""
    <div style="background:rgba(255,255,255,0.05); border-radius:10px; padding:0.8rem; font-size:0.75rem;">
        <p style="margin:0 0 4px 0; font-weight:700; color:#febd69 !important;">💡 How it works</p>
        <p style="margin:2px 0;">① Browse products & interact</p>
        <p style="margin:2px 0;">② Our AI learns your taste in real-time</p>
        <p style="margin:2px 0;">③ Recommendations update instantly</p>
    </div>
    """, unsafe_allow_html=True)


# ─── Top Navigation Bar ──────────────────────────────────────────────────────
st.markdown(f"""
<div class="topbar">
    <div>
        <div class="topbar-brand">🛒 Shop<span>Smart</span></div>
        <div class="topbar-tagline">Personalized shopping, powered by AI</div>
    </div>
    <div style="text-align:right;">
        <div style="font-size:0.85rem;">Hello, <strong>{selected_user['name']}</strong></div>
        <div style="font-size:0.75rem; opacity:0.6;">📍 {selected_user.get('location', '')}</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ─── Personalized Recommendations (Hero Section) ─────────────────────────────
recommendations = fetch_recommendations(uid)

st.markdown(f"""
<div class="section-title">
    <span class="accent">⚡</span> Recommended for You, {selected_user['name'].split()[0]}
</div>
""", unsafe_allow_html=True)

if recommendations:
    rec_cols = st.columns(5)
    for i, rec in enumerate(recommendations[:5]):
        with rec_cols[i]:
            st.markdown(f"""
            <div class="product-card">
                <div class="product-icon">{rec.get('image', '📦')}</div>
                <p class="product-title">{rec.get('title', 'Unknown')}</p>
                <p class="product-rating">{"⭐" * int(float(rec.get('rating', 0)))} {rec.get('rating', '')}</p>
                <p class="product-price"><span class="symbol">₹</span>{rec.get('price', 0):,}</p>
                <span class="product-category-tag">{rec.get('category', '')}</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"👁️ View", key=f"rec_view_{i}", use_container_width=True):
                st.session_state.selected_product = rec.get("item_id")
                send_event(uid, rec.get("item_id", ""), "view")
else:
    st.info("🛍️ Start shopping! Click on items below to get personalized recommendations.")


# ─── Product Detail Panel ────────────────────────────────────────────────────
if st.session_state.selected_product and st.session_state.selected_product in items_lookup:
    product = items_lookup[st.session_state.selected_product]

    st.markdown(f"""
    <div class="section-title">
        <span class="accent">🔎</span> Product Details
    </div>
    """, unsafe_allow_html=True)

    det_col1, det_col2 = st.columns([1, 2])
    with det_col1:
        st.markdown(f"""
        <div class="detail-panel" style="text-align:center;">
            <div style="font-size:5rem; padding:1.5rem 0;">{product.get('image', '📦')}</div>
            <span class="product-category-tag" style="font-size:0.8rem;">{product.get('category', '')}</span>
        </div>
        """, unsafe_allow_html=True)

    with det_col2:
        st.markdown(f"""
        <div class="detail-panel">
            <p class="detail-title">{product.get('title', '')}</p>
            <p class="product-rating" style="font-size:1rem;">{"⭐" * int(float(product.get('rating', 0)))} {product.get('rating', '')} / 5.0</p>
            <p class="detail-price"><span class="small">₹</span>{product.get('price', 0):,}</p>
            <span class="deal-badge">Great Deal</span>
            <p class="product-desc" style="font-size:0.9rem; margin-top:0.8rem;">{product.get('description', '')}</p>
        </div>
        """, unsafe_allow_html=True)

        # Action buttons
        btn1, btn2, btn3 = st.columns(3)
        with btn1:
            if st.button("🛒 Add to Cart", key="detail_purchase", type="primary", use_container_width=True):
                send_event(uid, product["item_id"], "purchase")
        with btn2:
            if st.button("❤️ Wishlist", key="detail_click", type="secondary", use_container_width=True):
                send_event(uid, product["item_id"], "click")
        with btn3:
            if st.button("🔗 Share", key="detail_view", type="secondary", use_container_width=True):
                send_event(uid, product["item_id"], "view")

    # ─── Similar Products (like Amazon's "Customers also viewed") ─────────
    st.markdown(f"""
    <div class="section-title">
        <span class="accent">🔄</span> Customers who viewed this also liked
    </div>
    """, unsafe_allow_html=True)

    # Find similar items: same category, excluding the current product
    same_cat = [it for it in items if it.get("category") == product.get("category") and it["item_id"] != product["item_id"]]
    # If not enough, pad with other high-rated items
    if len(same_cat) < 5:
        other_items = [it for it in items if it["item_id"] != product["item_id"] and it not in same_cat]
        other_items.sort(key=lambda x: x.get("rating", 0), reverse=True)
        same_cat.extend(other_items[:5 - len(same_cat)])

    sim_cols = st.columns(min(len(same_cat), 5))
    for i, sim in enumerate(same_cat[:5]):
        with sim_cols[i]:
            st.markdown(f"""
            <div class="product-card">
                <div class="product-icon">{sim.get('image', '📦')}</div>
                <p class="product-title">{sim.get('title', '')}</p>
                <p class="product-rating">{"⭐" * int(float(sim.get('rating', 0)))} {sim.get('rating', '')}</p>
                <p class="product-price"><span class="symbol">₹</span>{sim.get('price', 0):,}</p>
                <span class="product-category-tag">{sim.get('category', '')}</span>
            </div>
            """, unsafe_allow_html=True)
            if st.button("👁️ View", key=f"sim_{i}", use_container_width=True):
                st.session_state.selected_product = sim["item_id"]
                send_event(uid, sim["item_id"], "view")


# ─── Browse by Category ──────────────────────────────────────────────────────
st.markdown("""
<div class="section-title">
    <span class="accent">📁</span> Shop by Category
</div>
""", unsafe_allow_html=True)

categories = sorted(items_df["category"].unique().tolist())
cat_tabs = st.tabs(categories)

for idx, cat in enumerate(categories):
    with cat_tabs[idx]:
        cat_items = [it for it in items if it.get("category") == cat]
        cols = st.columns(min(len(cat_items), 5))
        for j, item in enumerate(cat_items[:5]):
            with cols[j]:
                st.markdown(f"""
                <div class="product-card">
                    <div class="product-icon">{item.get('image', '📦')}</div>
                    <p class="product-title">{item.get('title', '')}</p>
                    <p class="product-rating">{"⭐" * int(float(item.get('rating', 0)))} {item.get('rating', '')}</p>
                    <p class="product-price"><span class="symbol">₹</span>{item.get('price', 0):,}</p>
                </div>
                """, unsafe_allow_html=True)
                b1, b2 = st.columns(2)
                with b1:
                    if st.button("👁️", key=f"cat_{cat}_{j}_v", use_container_width=True):
                        st.session_state.selected_product = item["item_id"]
                        send_event(uid, item["item_id"], "view")
                with b2:
                    if st.button("🛒", key=f"cat_{cat}_{j}_p", use_container_width=True):
                        send_event(uid, item["item_id"], "purchase")

        # Show remaining items if more than 5
        if len(cat_items) > 5:
            with st.expander(f"View all {len(cat_items)} items in {cat}"):
                extra_cols = st.columns(min(len(cat_items) - 5, 5))
                for k, item in enumerate(cat_items[5:10]):
                    with extra_cols[k]:
                        st.markdown(f"""
                        <div class="product-card">
                            <div class="product-icon">{item.get('image', '📦')}</div>
                            <p class="product-title">{item.get('title', '')}</p>
                            <p class="product-rating">⭐ {item.get('rating', '')}</p>
                            <p class="product-price"><span class="symbol">₹</span>{item.get('price', 0):,}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        if st.button("👁️ View", key=f"cat_{cat}_{k}_extra", use_container_width=True):
                            st.session_state.selected_product = item["item_id"]
                            send_event(uid, item["item_id"], "view")


# ─── Trending Analytics ──────────────────────────────────────────────────────
st.markdown("""
<div class="section-title">
    <span class="accent">📊</span> Trending on ShopSmart
</div>
""", unsafe_allow_html=True)

chart1, chart2 = st.columns(2)
with chart1:
    top = items_df.nlargest(10, "rating")
    fig = px.bar(
        top, x="title", y="rating", color="category",
        color_discrete_sequence=px.colors.qualitative.Set2,
        title="🏆 Top 10 Highest-Rated Products"
    )
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", size=11), xaxis_tickangle=-45,
        margin=dict(t=50, b=120), title_font_size=14,
    )
    st.plotly_chart(fig, use_container_width=True)

with chart2:
    cat_counts = items_df["category"].value_counts().reset_index()
    cat_counts.columns = ["Category", "Products"]
    fig2 = px.pie(
        cat_counts, names="Category", values="Products",
        color_discrete_sequence=px.colors.qualitative.Set2,
        title="📁 Products by Category", hole=0.45
    )
    fig2.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", size=11), title_font_size=14,
    )
    st.plotly_chart(fig2, use_container_width=True)


# ─── Footer ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    <p style="margin:0 0 4px 0; font-size:1rem; font-weight:700;">🛒 Shop<span style="color:#febd69;">Smart</span></p>
    <p style="margin:0;">Real-Time AI Recommendation Engine · Built with FastAPI · Kafka · Scikit-learn · MongoDB · Redis · Streamlit</p>
    <p style="margin:4px 0 0 0; opacity:0.5;">© 2026 ShopSmart — Cloud Engineering Project</p>
</div>
""", unsafe_allow_html=True)

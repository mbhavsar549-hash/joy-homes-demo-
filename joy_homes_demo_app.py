import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
import random
from datetime import datetime, timedelta

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Joy Homes Platform — Demo",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Fonts & root */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    /* Hide Streamlit chrome */
    #MainMenu, footer, header { visibility: hidden; }

    /* Hero banner */
    .hero-banner {
        background: linear-gradient(135deg, #0f2027 0%, #1a3a4a 50%, #0d6e6e 100%);
        border-radius: 16px;
        padding: 36px 40px;
        margin-bottom: 24px;
        color: white;
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: "🏠";
        font-size: 180px;
        position: absolute;
        right: -20px; top: -20px;
        opacity: 0.07;
    }
    .hero-title { font-size: 2.6rem; font-weight: 800; margin: 0; letter-spacing: -1px; }
    .hero-sub   { font-size: 1.05rem; opacity: 0.8; margin-top: 8px; }
    .hero-badge {
        display: inline-block;
        background: rgba(255,255,255,0.15);
        border: 1px solid rgba(255,255,255,0.3);
        border-radius: 20px;
        padding: 4px 14px;
        font-size: 0.78rem;
        margin: 4px 4px 0 0;
    }

    /* Metric cards */
    .metric-card {
        background: white;
        border-radius: 14px;
        padding: 22px 20px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.07);
        border-left: 5px solid #0d6e6e;
        margin-bottom: 12px;
    }
    .metric-card h2 { font-size: 2rem; font-weight: 800; color: #0d6e6e; margin: 0; }
    .metric-card p  { color: #555; margin: 4px 0 0; font-size: 0.88rem; }

    /* Section headers */
    .section-header {
        font-size: 1.3rem;
        font-weight: 700;
        color: #0f2027;
        border-bottom: 3px solid #0d6e6e;
        padding-bottom: 8px;
        margin-bottom: 18px;
    }

    /* Property cards */
    .prop-card {
        background: white;
        border-radius: 14px;
        padding: 18px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08);
        margin-bottom: 14px;
        border-top: 4px solid #0d6e6e;
        transition: transform 0.15s;
    }
    .prop-card:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,0.12); }
    .prop-title { font-size: 1.05rem; font-weight: 700; color: #0f2027; margin: 0 0 4px; }
    .prop-price { font-size: 1.3rem; font-weight: 800; color: #0d6e6e; }
    .prop-badge {
        display: inline-block;
        background: #e8f8f5;
        color: #0d6e6e;
        border-radius: 8px;
        padding: 2px 10px;
        font-size: 0.75rem;
        font-weight: 600;
        margin: 2px;
    }

    /* Chat bubbles */
    .chat-user {
        background: #0d6e6e;
        color: white;
        border-radius: 18px 18px 4px 18px;
        padding: 12px 18px;
        margin: 8px 0;
        max-width: 75%;
        margin-left: auto;
        font-size: 0.92rem;
    }
    .chat-bot {
        background: #f0f4f8;
        color: #0f2027;
        border-radius: 18px 18px 18px 4px;
        padding: 12px 18px;
        margin: 8px 0;
        max-width: 80%;
        font-size: 0.92rem;
    }
    .chat-bot strong { color: #0d6e6e; }

    /* Agent status */
    .agent-card {
        background: #f8fffe;
        border: 1px solid #c8ede9;
        border-radius: 12px;
        padding: 14px 16px;
        margin-bottom: 10px;
    }
    .agent-name { font-weight: 700; color: #0f2027; font-size: 0.95rem; }
    .agent-status-on  { color: #16a34a; font-weight: 600; font-size: 0.8rem; }
    .agent-status-off { color: #dc2626; font-weight: 600; font-size: 0.8rem; }

    /* Pill tags */
    .pill {
        display: inline-block;
        background: #e0f2f1;
        color: #0d6e6e;
        border-radius: 20px;
        padding: 3px 12px;
        font-size: 0.78rem;
        font-weight: 600;
        margin: 3px;
    }
    .pill-red   { background: #fde8e8; color: #c53030; }
    .pill-amber { background: #fef3c7; color: #92400e; }
    .pill-blue  { background: #dbeafe; color: #1e40af; }

    /* Sidebar nav */
    [data-testid="stSidebar"] { background: #0f2027 !important; }
    [data-testid="stSidebar"] * { color: white !important; }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #0d6e6e, #0f9d9d);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 600;
        padding: 8px 20px;
    }
    .stButton > button:hover { opacity: 0.9; }

    /* Input */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #c8ede9;
    }
    .stSelectbox > div > div {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 10px 0 20px;'>
        <div style='font-size:2.5rem;'>🏠</div>
        <div style='font-size:1.3rem; font-weight:800; color:white;'>Joy Homes</div>
        <div style='font-size:0.75rem; color:#9ecfcf; margin-top:4px;'>Enterprise Platform Demo</div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "🏠 Platform Overview",
            "🔍 Property Search",
            "🤖 AI Chatbot",
            "🗺️ Nearby Amenities",
            "📈 Investment Portal",
            "🤝 Multi-Agent System",
            "📊 Analytics Dashboard",
            "🗓️ Sprint Roadmap",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.75rem; color:#9ecfcf; text-align:center;'>
        Prepared for<br>
        <strong style='color:white; font-size:0.9rem;'>Mr. Upesh Kanade</strong><br>
        <span style='color:#9ecfcf;'>Pune, Maharashtra</span><br><br>
        Consultant: Mayur Bhavsar<br>
        <span style='color:#9ecfcf;'>MB-RE-2026-002 | April 2026</span>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — PLATFORM OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Platform Overview":
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title">🏠 Joy Homes</div>
        <div class="hero-sub">AI-Powered · Microservices · Scalable to Millions of Users</div>
        <div style="margin-top:14px;">
            <span class="hero-badge">✅ Next.js 14</span>
            <span class="hero-badge">✅ Python + Django + FastAPI</span>
            <span class="hero-badge">✅ LangChain + RAG + GPT-4o</span>
            <span class="hero-badge">✅ Kubernetes + AWS</span>
            <span class="hero-badge">✅ Elasticsearch</span>
            <span class="hero-badge">✅ Kafka</span>
            <span class="hero-badge">✅ CrewAI Multi-Agent</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # KPI metrics
    col1, col2, col3, col4 = st.columns(4)
    kpis = [
        ("10M+", "Target Users"),
        ("5M+", "Property Listings"),
        ("12", "Platform Modules"),
        ("₹15L", "Full Platform Budget"),
    ]
    for col, (val, label) in zip([col1, col2, col3, col4], kpis):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h2>{val}</h2>
                <p>{label}</p>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # 12 Modules
    st.markdown('<div class="section-header">12 Core Platform Modules</div>', unsafe_allow_html=True)

    modules = [
        ("🏘️", "Rent Pe Dila", "Flat, Bungalow, Shop, PG rentals", "Critical", "#0d6e6e"),
        ("🏡", "Ghar Dila", "Buy/Sell: Flat, Plot, Villa, Farmhouse", "Critical", "#0d6e6e"),
        ("🛋️", "Ghar Saja", "Interior design marketplace", "High", "#1a73e8"),
        ("💰", "Paise Badha", "Investor portal & ROI tracking", "Critical", "#0d6e6e"),
        ("🏢", "Invest Kara", "Commercial investment channel", "Critical", "#0d6e6e"),
        ("🏖️", "Khushi Dila", "Holiday & resort properties", "Medium", "#f59e0b"),
        ("🌿", "Health Badha", "Wellness & health-focused homes", "Medium", "#f59e0b"),
        ("🧱", "Dhanda Badha", "Building materials marketplace", "High", "#1a73e8"),
        ("👷", "Kam Dila", "Labour & contractor marketplace", "High", "#1a73e8"),
        ("📣", "Brand Bana", "Agent & builder branding", "Medium", "#f59e0b"),
        ("📰", "News Dikha", "Real estate news & videos", "Medium", "#f59e0b"),
        ("🏗️", "Builder Bana", "Complete builder ecosystem", "High", "#1a73e8"),
    ]

    cols = st.columns(3)
    for i, (icon, name, desc, priority, color) in enumerate(modules):
        with cols[i % 3]:
            p_color = "#dc2626" if priority == "Critical" else ("#1a73e8" if priority == "High" else "#f59e0b")
            st.markdown(f"""
            <div class="prop-card" style="border-top-color:{color};">
                <div style="font-size:1.8rem;">{icon}</div>
                <div class="prop-title">{name}</div>
                <div style="font-size:0.82rem; color:#666; margin:4px 0;">{desc}</div>
                <span style="background:{p_color}22; color:{p_color}; border-radius:8px;
                      padding:2px 10px; font-size:0.75rem; font-weight:700;">{priority}</span>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Architecture layers
    st.markdown('<div class="section-header">Enterprise Architecture Layers</div>', unsafe_allow_html=True)
    layers = [
        ("🖥️ CLIENT TIER", "Next.js 14 Web · React Native Mobile · Admin Dashboard · Investor Portal", "#0d6e6e"),
        ("🔀 API GATEWAY", "Kong / AWS API Gateway · Rate Limiting · Auth · SSL · Load Balancing", "#1a73e8"),
        ("⚙️ MICROSERVICES", "User · Property · Search · AI · Notification · Payment · Media · Analytics · Builder", "#7c3aed"),
        ("🤖 AI / ML TIER", "FastAPI AI Server · RAG Engine (LangChain) · CrewAI Multi-Agent · GPT-4o · ML Recommender", "#dc2626"),
        ("🗄️ DATA TIER", "PostgreSQL · MongoDB · Redis · Elasticsearch · AWS S3 · Apache Kafka", "#f59e0b"),
        ("☁️ INFRASTRUCTURE", "AWS (EC2+ECS+RDS+CloudFront) · Docker + Kubernetes · GitHub Actions CI/CD · Prometheus+Grafana", "#16a34a"),
    ]
    for label, detail, color in layers:
        st.markdown(f"""
        <div style="background:white; border-radius:12px; padding:14px 18px; margin-bottom:10px;
                    box-shadow:0 2px 8px rgba(0,0,0,0.06); border-left:5px solid {color};">
            <div style="font-weight:700; color:{color}; font-size:0.9rem;">{label}</div>
            <div style="color:#444; font-size:0.84rem; margin-top:4px;">{detail}</div>
        </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — PROPERTY SEARCH
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔍 Property Search":
    st.markdown('<div class="hero-banner"><div class="hero-title">🔍 Property Search</div><div class="hero-sub">Powered by Elasticsearch · Geo-Search · Smart Filters</div></div>', unsafe_allow_html=True)

    # Search bar
    col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
    with col1:
        keyword = st.text_input("Search", placeholder="2BHK flat near Pune Station under ₹50L...")
    with col2:
        prop_type = st.selectbox("Type", ["All", "Flat", "Villa", "Plot", "Shop", "PG", "Farmhouse"])
    with col3:
        locality = st.selectbox("Locality", ["All of Pune", "Kharadi", "Baner", "Hinjewadi", "Wakad", "Koregaon Park", "Hadapsar"])
    with col4:
        st.markdown("<br>", unsafe_allow_html=True)
        search_btn = st.button("🔍 Search")

    col_a, col_b = st.columns([1, 3])
    with col_a:
        st.markdown("**Filters**")
        budget = st.slider("Budget (₹ Lakhs)", 10, 500, (30, 150))
        bedrooms = st.multiselect("Bedrooms", ["1BHK", "2BHK", "3BHK", "4BHK+"], default=["2BHK"])
        amenities = st.multiselect("Amenities", ["Parking", "Gym", "Swimming Pool", "Club House", "Garden"])
        furnished = st.selectbox("Furnishing", ["Any", "Furnished", "Semi-furnished", "Unfurnished"])
        sort_by = st.selectbox("Sort By", ["Relevance", "Price: Low to High", "Price: High to Low", "Newest First"])

    with col_b:
        st.markdown(f"**Showing 6 properties** in {locality} · Elasticsearch powered")

        properties = [
            {"title": "3BHK Luxury Flat — Marvel Brisa", "locality": "Kharadi", "price": "₹1.2 Cr", "size": "1450 sqft",
             "type": "Flat", "furnished": "Semi-furnished", "tags": ["Parking", "Gym", "Pool"], "badge": "FEATURED"},
            {"title": "2BHK Modern Apartment — Kolte Patil", "locality": "Wakad", "price": "₹68 L", "size": "980 sqft",
             "type": "Flat", "furnished": "Unfurnished", "tags": ["Parking", "Garden"], "badge": "NEW"},
            {"title": "Commercial Shop — IT Park Road", "locality": "Hinjewadi", "price": "₹45 L", "size": "400 sqft",
             "type": "Shop", "furnished": "Bare Shell", "tags": ["Parking"], "badge": "INVESTMENT"},
            {"title": "4BHK Villa — Amanora Township", "locality": "Hadapsar", "price": "₹2.8 Cr", "size": "3200 sqft",
             "type": "Villa", "furnished": "Furnished", "tags": ["Pool", "Club House", "Garden", "Gym"], "badge": "PREMIUM"},
            {"title": "2BHK Budget Flat — Nyati Eternity", "locality": "Baner", "price": "₹55 L", "size": "820 sqft",
             "type": "Flat", "furnished": "Semi-furnished", "tags": ["Parking"], "badge": "HOT DEAL"},
            {"title": "Residential Plot — NIBM Road", "locality": "Kondhwa", "price": "₹38 L", "size": "1800 sqft",
             "type": "Plot", "furnished": "—", "tags": ["Corner Plot", "RERA Approved"], "badge": "VERIFIED"},
        ]

        for p in properties:
            badge_color = {"FEATURED": "#7c3aed", "NEW": "#16a34a", "INVESTMENT": "#1a73e8",
                           "PREMIUM": "#0d6e6e", "HOT DEAL": "#dc2626", "VERIFIED": "#059669"}.get(p["badge"], "#0d6e6e")
            tags_html = "".join([f'<span class="prop-badge">{t}</span>' for t in p["tags"]])
            st.markdown(f"""
            <div class="prop-card">
                <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                    <div>
                        <div class="prop-title">{p["title"]}</div>
                        <div style="color:#666; font-size:0.82rem; margin:2px 0;">📍 {p["locality"]} &nbsp;|&nbsp; 📐 {p["size"]} &nbsp;|&nbsp; 🛋️ {p["furnished"]}</div>
                    </div>
                    <div style="text-align:right;">
                        <span style="background:{badge_color}; color:white; border-radius:8px; padding:3px 10px;
                                     font-size:0.72rem; font-weight:700;">{p["badge"]}</span>
                        <div class="prop-price" style="margin-top:4px;">{p["price"]}</div>
                    </div>
                </div>
                <div style="margin-top:8px;">{tags_html}</div>
                <div style="margin-top:10px; display:flex; gap:8px;">
                    <button style="background:#0d6e6e; color:white; border:none; border-radius:8px;
                                   padding:5px 14px; font-size:0.8rem; cursor:pointer;">📞 Contact</button>
                    <button style="background:#f0f4f8; color:#0f2027; border:none; border-radius:8px;
                                   padding:5px 14px; font-size:0.8rem; cursor:pointer;">💾 Save</button>
                    <button style="background:#f0f4f8; color:#0f2027; border:none; border-radius:8px;
                                   padding:5px 14px; font-size:0.8rem; cursor:pointer;">🗺️ Map View</button>
                </div>
            </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — AI CHATBOT
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🤖 AI Chatbot":
    st.markdown('<div class="hero-banner"><div class="hero-title">🤖 AI Chatbot</div><div class="hero-sub">LangChain + RAG + GPT-4o · Answers every query 24×7</div></div>', unsafe_allow_html=True)

    # Tech pills
    st.markdown("""
    <div style="margin-bottom:16px;">
        <span class="pill">🔗 LangChain</span>
        <span class="pill">📚 RAG + ChromaDB</span>
        <span class="pill">🧠 GPT-4o</span>
        <span class="pill">⚡ FastAPI</span>
        <span class="pill">💬 WhatsApp Integration</span>
    </div>
    """, unsafe_allow_html=True)

    # Quick prompts
    st.markdown("**Try a quick question:**")
    qcols = st.columns(3)
    quick_qs = [
        "2BHK flats under ₹50L near Pune metro",
        "What documents needed to buy flat in Maharashtra?",
        "ROI on investing in Kharadi commercial shop",
        "Best localities for investment in Pune 2026",
        "Tell me about XYZ Builder's reputation",
        "Interior design cost for 1000 sqft flat",
    ]
    for i, q in enumerate(quick_qs):
        with qcols[i % 3]:
            if st.button(q, key=f"qq_{i}"):
                st.session_state["chat_input"] = q

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "bot", "content": "🙏 Namaste! I am Joy Homes AI Assistant. I can help you with property search, investment advice, legal queries, builder information, and more. How can I help you today?"}
        ]

    # Display chat history
    st.markdown("---")
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] == "bot":
                st.markdown(f'<div class="chat-bot">🤖 <strong>Joy Homes AI:</strong><br>{msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="chat-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)

    # Pre-built AI responses (simulated RAG)
    ai_responses = {
        "2bhk": "I found **14 matching properties** for 2BHK flats near Pune metro stations:\n\n🏠 **Kolte Patil Life Republic** – Hinjewadi Ph1 | ₹62L | 950 sqft | Semi-furnished\n🏠 **Godrej Infinity** – Wakad | ₹71L | 1020 sqft | Unfurnished\n🏠 **Rohan Ananta** – Ravet | ₹58L | 880 sqft | Unfurnished\n\n📍 All within 2km of metro stations. Shall I schedule site visits?",
        "document": "📋 **Documents Required to Buy a Flat in Maharashtra:**\n\n1. **Identity Proof** – Aadhaar, PAN Card\n2. **Address Proof** – Aadhaar, Passport, Utility Bill\n3. **Income Proof** – 3 months salary slips, ITR last 2 years\n4. **Bank Statements** – 6 months\n5. **Property Documents** – Title Deed, Sale Agreement, Encumbrance Certificate\n6. **RERA Registration** of the project\n7. **NOC** from society/builder\n8. **Stamp Duty & Registration** – 5% + 1% in Maharashtra\n\nWould you like help with the legal verification process?",
        "roi": "📈 **ROI Analysis — Kharadi Commercial Shop (2026)**\n\n- Average shop price: ₹40–65L (400–600 sqft)\n- Current monthly rental yield: ₹18,000–35,000\n- **Rental ROI: 6–8% per annum**\n- Expected capital appreciation: **12–18% over 3 years**\n- Kharadi IT park expansion driving demand ⬆️\n\n💡 *Verdict: HIGH INVESTMENT POTENTIAL — recommended for medium-term investors*\n\nShall I generate a detailed investment report?",
        "default": "Thank you for your query! Our AI is analyzing your request using our property database and market intelligence. Based on your requirements, I can provide detailed property recommendations, investment analysis, or connect you with our expert agents. What specific information are you looking for?"
    }

    # Chat input
    user_input = st.text_input("Ask anything about properties, investment, or real estate...",
                                value=st.session_state.get("chat_input", ""),
                                key="chat_widget",
                                placeholder="e.g. Show me 2BHK flats under ₹50L near metro...")

    col_send, col_clear = st.columns([1, 5])
    with col_send:
        send = st.button("📨 Send")
    with col_clear:
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = [{"role": "bot", "content": "🙏 Namaste! I am Joy Homes AI Assistant. How can I help you today?"}]
            st.rerun()

    if send and user_input.strip():
        st.session_state.messages.append({"role": "user", "content": user_input})
        lower = user_input.lower()
        if "2bhk" in lower or "flat" in lower or "metro" in lower:
            response = ai_responses["2bhk"]
        elif "document" in lower or "legal" in lower or "paper" in lower:
            response = ai_responses["document"]
        elif "roi" in lower or "invest" in lower or "return" in lower or "kharadi" in lower:
            response = ai_responses["roi"]
        else:
            response = ai_responses["default"]
        st.session_state.messages.append({"role": "bot", "content": response})
        if "chat_input" in st.session_state:
            del st.session_state["chat_input"]
        st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 4 — NEARBY AMENITIES
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🗺️ Nearby Amenities":
    st.markdown('<div class="hero-banner"><div class="hero-title">🗺️ Nearby Amenities Radar</div><div class="hero-sub">Google Maps API + Places API · 2km Radius · Live Distance & Travel Time</div></div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([3, 2, 1])
    with col1:
        property_address = st.text_input("Property / Location", value="Kharadi, Pune, Maharashtra")
    with col2:
        radius = st.slider("Search Radius (km)", 0.5, 5.0, 2.0, 0.5)
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        st.button("📍 Fetch Amenities")

    categories = st.multiselect(
        "Show Categories",
        ["🚉 Transport", "🏫 Education", "🏥 Healthcare", "🛕 Worship", "🛒 Shopping", "🍽️ Restaurants", "🌳 Parks", "🏦 Banking"],
        default=["🚉 Transport", "🏫 Education", "🏥 Healthcare"],
    )

    # Simulated amenities
    amenities_data = {
        "🚉 Transport": [
            {"name": "Pune Junction Railway Station", "dist": "3.2 km", "time": "8 min drive", "rating": 4.2},
            {"name": "Kharadi Bus Stop", "dist": "0.3 km", "time": "4 min walk", "rating": 4.0},
            {"name": "Ramwadi Metro Station (Line 2)", "dist": "1.1 km", "time": "14 min walk", "rating": 4.5},
        ],
        "🏫 Education": [
            {"name": "Symbiosis International School", "dist": "1.4 km", "time": "5 min drive", "rating": 4.7},
            {"name": "Indira College of Engineering", "dist": "2.1 km", "time": "7 min drive", "rating": 4.3},
            {"name": "EuroKids Preschool", "dist": "0.6 km", "time": "8 min walk", "rating": 4.4},
        ],
        "🏥 Healthcare": [
            {"name": "Columbia Asia Hospital", "dist": "1.8 km", "time": "6 min drive", "rating": 4.6},
            {"name": "Medicover Hospital", "dist": "0.9 km", "time": "11 min walk", "rating": 4.4},
            {"name": "Dr. Joshi Clinic", "dist": "0.2 km", "time": "3 min walk", "rating": 4.2},
        ],
        "🛕 Worship": [
            {"name": "Shri Siddhivinayak Temple", "dist": "0.5 km", "time": "7 min walk", "rating": 4.8},
            {"name": "St. Francis Church", "dist": "1.3 km", "time": "4 min drive", "rating": 4.5},
        ],
        "🛒 Shopping": [
            {"name": "Phoenix Marketcity Pune", "dist": "4.1 km", "time": "12 min drive", "rating": 4.5},
            {"name": "D-Mart Kharadi", "dist": "0.7 km", "time": "9 min walk", "rating": 4.3},
        ],
        "🍽️ Restaurants": [
            {"name": "Vaishali Restaurant", "dist": "1.6 km", "time": "5 min drive", "rating": 4.6},
            {"name": "McDonald's Kharadi", "dist": "0.4 km", "time": "5 min walk", "rating": 4.0},
        ],
        "🌳 Parks": [
            {"name": "Eon IT Park Garden", "dist": "0.3 km", "time": "4 min walk", "rating": 4.3},
            {"name": "Nagar Road Joggers Park", "dist": "1.2 km", "time": "15 min walk", "rating": 4.1},
        ],
        "🏦 Banking": [
            {"name": "HDFC Bank ATM", "dist": "0.1 km", "time": "2 min walk", "rating": 4.0},
            {"name": "SBI Branch Kharadi", "dist": "0.5 km", "time": "6 min walk", "rating": 4.2},
        ],
    }

    # Map visualization using plotly scatter
    np.random.seed(42)
    center_lat, center_lon = 18.5529, 73.9442  # Kharadi

    fig = go.Figure()
    # Property marker
    fig.add_trace(go.Scattermapbox(
        lat=[center_lat], lon=[center_lon],
        mode='markers+text',
        marker=dict(size=20, color='#dc2626'),
        text=["🏠 Property"],
        textposition="top center",
        name="Your Property",
    ))

    colors_map = {
        "🚉 Transport": "#1a73e8", "🏫 Education": "#16a34a", "🏥 Healthcare": "#dc2626",
        "🛕 Worship": "#f59e0b", "🛒 Shopping": "#7c3aed", "🍽️ Restaurants": "#0d6e6e",
        "🌳 Parks": "#059669", "🏦 Banking": "#374151",
    }

    for cat in categories:
        if cat in amenities_data:
            lats, lons, names = [], [], []
            for a in amenities_data[cat]:
                lats.append(center_lat + np.random.uniform(-0.01, 0.01))
                lons.append(center_lon + np.random.uniform(-0.01, 0.01))
                names.append(f"{a['name']} ({a['dist']})")
            fig.add_trace(go.Scattermapbox(
                lat=lats, lon=lons,
                mode='markers',
                marker=dict(size=12, color=colors_map.get(cat, "#666")),
                text=names,
                hoverinfo='text',
                name=cat,
            ))

    fig.update_layout(
        mapbox=dict(style="open-street-map", center=dict(lat=center_lat, lon=center_lon), zoom=14),
        height=380,
        margin=dict(l=0, r=0, t=0, b=0),
        legend=dict(bgcolor="rgba(255,255,255,0.9)", bordercolor="#ccc", borderwidth=1),
    )
    st.plotly_chart(fig, use_container_width=True)

    # Amenity list
    for cat in categories:
        if cat in amenities_data:
            st.markdown(f"**{cat}**")
            for a in amenities_data[cat]:
                stars = "⭐" * int(a["rating"])
                st.markdown(f"""
                <div style="background:white; border-radius:10px; padding:12px 16px; margin:6px 0;
                            box-shadow:0 1px 6px rgba(0,0,0,0.06); display:flex; justify-content:space-between;">
                    <div>
                        <strong>{a["name"]}</strong><br>
                        <span style="color:#666; font-size:0.8rem;">{stars} {a["rating"]}</span>
                    </div>
                    <div style="text-align:right; font-size:0.85rem; color:#0d6e6e;">
                        <strong>{a["dist"]}</strong><br>
                        <span style="color:#888;">{a["time"]}</span>
                    </div>
                </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 5 — INVESTMENT PORTAL
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📈 Investment Portal":
    st.markdown('<div class="hero-banner"><div class="hero-title">📈 Investment Portal</div><div class="hero-sub">Paise Badha · ROI Calculator · Portfolio Tracker · ML Price Prediction</div></div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["💰 ROI Calculator", "📊 Portfolio Tracker", "🔮 Price Prediction"])

    with tab1:
        st.markdown("### EMI & ROI Calculator")
        col1, col2 = st.columns(2)
        with col1:
            prop_value = st.number_input("Property Value (₹ Lakhs)", 20, 500, 75)
            down_pct = st.slider("Down Payment (%)", 10, 40, 20)
            loan_rate = st.slider("Home Loan Interest Rate (%)", 7.0, 12.0, 8.5, 0.1)
            loan_tenure = st.slider("Loan Tenure (Years)", 5, 30, 20)
            monthly_rent = st.number_input("Expected Monthly Rent (₹)", 5000, 100000, 25000)
            appreciation = st.slider("Expected Annual Appreciation (%)", 3.0, 20.0, 10.0, 0.5)

        with col2:
            loan_amount = prop_value * (1 - down_pct / 100)
            monthly_rate = loan_rate / (12 * 100)
            n_months = loan_tenure * 12
            emi = loan_amount * 100000 * monthly_rate * (1 + monthly_rate) ** n_months / ((1 + monthly_rate) ** n_months - 1)
            annual_rent = monthly_rent * 12
            rental_roi = (annual_rent / (prop_value * 100000)) * 100
            value_5yr = prop_value * (1 + appreciation / 100) ** 5

            st.markdown(f"""
            <div class="metric-card">
                <h2>₹{emi:,.0f}/mo</h2><p>Monthly EMI</p>
            </div>""", unsafe_allow_html=True)
            st.markdown(f"""
            <div class="metric-card" style="border-left-color:#16a34a;">
                <h2>{rental_roi:.1f}%</h2><p>Annual Rental ROI</p>
            </div>""", unsafe_allow_html=True)
            st.markdown(f"""
            <div class="metric-card" style="border-left-color:#7c3aed;">
                <h2>₹{value_5yr:.1f}L</h2><p>Estimated Value in 5 Years</p>
            </div>""", unsafe_allow_html=True)
            st.markdown(f"""
            <div class="metric-card" style="border-left-color:#f59e0b;">
                <h2>₹{value_5yr - prop_value:.1f}L</h2><p>Capital Gain (5 Years)</p>
            </div>""", unsafe_allow_html=True)

        # Year-by-year value chart
        years = list(range(0, 11))
        values = [prop_value * (1 + appreciation / 100) ** y for y in years]
        fig = px.area(x=years, y=values, labels={"x": "Years", "y": "Value (₹ Lakhs)"},
                      title="Property Value Appreciation Over 10 Years", color_discrete_sequence=["#0d6e6e"])
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.markdown("### My Investment Portfolio")
        portfolio = pd.DataFrame({
            "Property": ["Shop — Kharadi IT Park", "2BHK Flat — Baner", "Plot — Wagholi", "Studio — Hinjewadi"],
            "Invested (₹L)": [45, 68, 32, 38],
            "Current Value (₹L)": [58, 85, 44, 51],
            "Monthly Rent (₹)": [22000, 28000, 0, 18000],
            "Status": ["Rented", "Rented", "Vacant", "Rented"],
        })
        portfolio["Gain (₹L)"] = portfolio["Current Value (₹L)"] - portfolio["Invested (₹L)"]
        portfolio["ROI %"] = ((portfolio["Gain (₹L)"] / portfolio["Invested (₹L)"]) * 100).round(1)
        st.dataframe(portfolio, use_container_width=True, hide_index=True)

        total_invested = portfolio["Invested (₹L)"].sum()
        total_current = portfolio["Current Value (₹L)"].sum()
        total_rent = portfolio["Monthly Rent (₹)"].sum()
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Invested", f"₹{total_invested}L")
        c2.metric("Current Portfolio Value", f"₹{total_current}L", f"+₹{total_current-total_invested}L")
        c3.metric("Monthly Rental Income", f"₹{total_rent:,}")

    with tab3:
        st.markdown("### ML Price Prediction Engine")
        st.info("🤖 Our ML model is trained on 2M+ Pune property transactions to predict fair market value.")
        c1, c2, c3 = st.columns(3)
        with c1:
            bhk = st.selectbox("BHK", ["1BHK", "2BHK", "3BHK", "4BHK+"])
            area_sqft = st.slider("Area (sqft)", 400, 3000, 950)
        with c2:
            pred_locality = st.selectbox("Locality", ["Kharadi", "Baner", "Hinjewadi", "Koregaon Park", "Hadapsar", "Wakad"])
            floor_no = st.slider("Floor Number", 0, 30, 5)
        with c3:
            age_yrs = st.slider("Building Age (Years)", 0, 20, 2)
            pred_amenities = st.multiselect("Amenities", ["Parking", "Gym", "Pool", "Club House"], default=["Parking"])

        if st.button("🔮 Predict Price"):
            base_rates = {"Kharadi": 8200, "Baner": 9500, "Hinjewadi": 7800, "Koregaon Park": 14000, "Hadapsar": 7200, "Wakad": 8800}
            base = base_rates.get(pred_locality, 8000)
            amenity_bonus = len(pred_amenities) * 200
            floor_bonus = floor_no * 50
            age_penalty = age_yrs * 100
            rate = base + amenity_bonus + floor_bonus - age_penalty
            predicted = (rate * area_sqft) / 100000
            low, high = predicted * 0.93, predicted * 1.07

            st.success(f"🏠 **Predicted Market Value: ₹{predicted:.1f} Lakhs** (Range: ₹{low:.1f}L – ₹{high:.1f}L)")
            st.markdown(f"""
            <div style="background:#f0f9f6; border-radius:12px; padding:16px; margin-top:12px;">
                <strong>ML Model Analysis:</strong><br>
                • Rate per sqft: ₹{rate:,} | Area: {area_sqft} sqft<br>
                • Locality premium ({pred_locality}): Applied ✅<br>
                • Amenity score: +₹{amenity_bonus}/sqft<br>
                • Confidence: <strong>87.3%</strong> (based on 2,847 comparable transactions)
            </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 6 — MULTI-AGENT SYSTEM
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🤝 Multi-Agent System":
    st.markdown('<div class="hero-banner"><div class="hero-title">🤝 Multi-Agent Automation</div><div class="hero-sub">CrewAI · 6 Specialized Agents · Fully Automated Lead & Marketing</div></div>', unsafe_allow_html=True)

    agents = [
        {"name": "Lead Follow-Up Agent", "role": "Contacts new leads via WhatsApp/Email within 5 minutes", "tools": "WhatsApp API · SES · CRM API", "status": True, "tasks_today": 142},
        {"name": "Property Matcher Agent", "role": "Matches user requirements to listings & sends daily recommendations", "tools": "Elasticsearch · ML Model", "status": True, "tasks_today": 89},
        {"name": "Price Analysis Agent", "role": "Monitors market trends & alerts investors of opportunities", "tools": "Python · PostgreSQL · News API", "status": True, "tasks_today": 34},
        {"name": "Social Media Agent", "role": "Auto-publishes new listings to Instagram, Facebook, Google", "tools": "Meta API · Google Ads API", "status": False, "tasks_today": 0},
        {"name": "Content Generation Agent", "role": "Writes SEO-optimized descriptions, blog posts & news summaries", "tools": "GPT-4o · LangChain", "status": True, "tasks_today": 67},
        {"name": "Investor Report Agent", "role": "Generates weekly portfolio reports for premium investors", "tools": "Python · Matplotlib · Razorpay", "status": True, "tasks_today": 12},
    ]

    col1, col2 = st.columns([2, 1])
    with col1:
        for ag in agents:
            status_html = '<span class="agent-status-on">● ACTIVE</span>' if ag["status"] else '<span class="agent-status-off">● PAUSED</span>'
            st.markdown(f"""
            <div class="agent-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div class="agent-name">🤖 {ag["name"]}</div>
                        <div style="color:#555; font-size:0.82rem; margin:4px 0;">{ag["role"]}</div>
                        <div style="color:#0d6e6e; font-size:0.78rem;"><strong>Tools:</strong> {ag["tools"]}</div>
                    </div>
                    <div style="text-align:right;">
                        {status_html}<br>
                        <span style="font-size:0.8rem; color:#374151;">{ag["tasks_today"]} tasks today</span>
                    </div>
                </div>
            </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown("**Tasks Completed Today**")
        tasks = {ag["name"].split(" ")[0]: ag["tasks_today"] for ag in agents}
        fig = px.bar(
            x=list(tasks.values()), y=list(tasks.keys()),
            orientation='h', color_discrete_sequence=["#0d6e6e"],
            labels={"x": "Tasks", "y": ""},
        )
        fig.update_layout(height=380, margin=dict(l=0, r=0, t=10, b=0))
        st.plotly_chart(fig, use_container_width=True)

    # Cross-platform ad engine
    st.markdown("---")
    st.markdown('<div class="section-header">🎯 Cross-Platform Advertising Engine</div>', unsafe_allow_html=True)
    st.markdown("When a property ad is created, it auto-syncs to all platforms:")

    platforms = [
        ("📸 Instagram", "#e1306c", "Visual story + reel"),
        ("📘 Facebook", "#1877f2", "Boosted post + carousel"),
        ("💬 WhatsApp", "#25d366", "Broadcast to opted-in leads"),
        ("🔍 Google", "#4285f4", "Search + display ads"),
        ("💼 LinkedIn", "#0a66c2", "Commercial/builder audience"),
    ]
    pcols = st.columns(5)
    for col, (name, color, desc) in zip(pcols, platforms):
        with col:
            st.markdown(f"""
            <div style="background:white; border-radius:12px; padding:16px; text-align:center;
                        box-shadow:0 2px 8px rgba(0,0,0,0.08); border-top:4px solid {color};">
                <div style="font-size:1.6rem;">{name.split()[0]}</div>
                <div style="font-weight:700; font-size:0.85rem; color:{color};">{name.split()[1]}</div>
                <div style="color:#666; font-size:0.75rem; margin-top:4px;">{desc}</div>
                <div style="color:#16a34a; font-size:0.75rem; margin-top:6px; font-weight:600;">✅ Auto-sync</div>
            </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 7 — ANALYTICS DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📊 Analytics Dashboard":
    st.markdown('<div class="hero-banner"><div class="hero-title">📊 Analytics Dashboard</div><div class="hero-sub">Google Analytics 4 · Mixpanel · Custom BI · Real-Time Monitoring</div></div>', unsafe_allow_html=True)

    np.random.seed(7)
    dates = pd.date_range("2026-01-01", periods=90, freq="D")

    col1, col2, col3, col4 = st.columns(4)
    metrics = [("48,320", "Daily Active Users", "+22%"), ("3,840", "Property Views/Hr", "+15%"),
               ("287", "Leads Today", "+31%"), ("₹12.4L", "Revenue This Month", "+18%")]
    for col, (val, label, delta) in zip([col1, col2, col3, col4], metrics):
        col.metric(label, val, delta)

    st.markdown("---")
    c1, c2 = st.columns(2)

    with c1:
        users = np.cumsum(np.random.randint(800, 2000, 90))
        fig = px.line(x=dates, y=users, title="Cumulative User Growth (90 Days)",
                      color_discrete_sequence=["#0d6e6e"], labels={"x": "Date", "y": "Users"})
        fig.update_traces(fill='tozeroy', fillcolor='rgba(13,110,110,0.1)')
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        modules = ["Rent", "Buy/Sell", "Investment", "Interior", "Builder", "Labour", "News"]
        views = [32, 28, 18, 10, 7, 3, 2]
        fig = px.pie(values=views, names=modules, title="Traffic by Module",
                     color_discrete_sequence=px.colors.sequential.Teal)
        fig.update_layout(height=300, margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        localities = ["Kharadi", "Baner", "Hinjewadi", "Wakad", "Koregaon Park", "Hadapsar"]
        lead_counts = [85, 72, 63, 58, 41, 39]
        fig = px.bar(x=localities, y=lead_counts, title="Leads by Locality",
                     color_discrete_sequence=["#0d6e6e"], labels={"x": "Locality", "y": "Leads"})
        fig.update_layout(height=280, margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig, use_container_width=True)

    with c4:
        sources = ["Organic Search", "Direct", "WhatsApp Bot", "Social Media", "Referral"]
        traffic = [38, 22, 20, 15, 5]
        fig = px.bar(x=sources, y=traffic, title="Traffic Sources (%)",
                     color_discrete_sequence=["#1a73e8"], labels={"x": "", "y": "%"})
        fig.update_layout(height=280, margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig, use_container_width=True)

    # System health
    st.markdown('<div class="section-header">⚙️ Microservices Health Monitor</div>', unsafe_allow_html=True)
    services = [
        ("User Service", "10M+ users", "99.9%", "#16a34a"),
        ("Property Service", "5M+ listings", "99.8%", "#16a34a"),
        ("Search Service", "1000 req/sec", "99.7%", "#16a34a"),
        ("AI/Chatbot Service", "Async scale", "99.5%", "#16a34a"),
        ("Notification Service", "10M msg/day", "99.9%", "#16a34a"),
        ("Payment Service", "PCI compliant", "100%", "#16a34a"),
    ]
    scols = st.columns(3)
    for i, (name, cap, uptime, color) in enumerate(services):
        with scols[i % 3]:
            st.markdown(f"""
            <div style="background:white; border-radius:10px; padding:14px; box-shadow:0 1px 6px rgba(0,0,0,0.06);
                        margin-bottom:10px; border-left:4px solid {color};">
                <strong style="font-size:0.9rem;">{name}</strong><br>
                <span style="color:#666; font-size:0.78rem;">{cap}</span><br>
                <span style="color:{color}; font-weight:700;">● {uptime} Uptime</span>
            </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 8 — SPRINT ROADMAP
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🗓️ Sprint Roadmap":
    st.markdown('<div class="hero-banner"><div class="hero-title">🗓️ Agile Sprint Roadmap</div><div class="hero-sub">17 Sprints · 40 Weeks · Agile/Scrum · Bi-weekly Demos to Mr. Upesh Kanade</div></div>', unsafe_allow_html=True)

    sprints = [
        ("S0", "Wk 1–2", "Project Kickoff", "SRS, Figma wireframes, AWS setup, GitHub repos", "Done"),
        ("S1", "Wk 3–4", "User Service", "Registration, OTP, Google OAuth, RBAC, JWT", "Done"),
        ("S2", "Wk 5–6", "Property Service", "Listing CRUD, S3 media upload, admin verification", "In Progress"),
        ("S3", "Wk 7–8", "Search Service", "Elasticsearch, geo-search, filters, Google Maps", "Upcoming"),
        ("S4", "Wk 9–10", "Web Frontend Phase 1", "Next.js homepage, listing pages, search UI", "Upcoming"),
        ("S5", "Wk 11–12", "Mobile App Phase 1", "React Native, navigation, OTP login, property screens", "Upcoming"),
        ("S6", "Wk 13–14", "Investor Portal", "ROI calculator, portfolio tracker, premium dashboard", "Upcoming"),
        ("S7", "Wk 15–16", "WhatsApp Bot + Notifications", "Lead automation, Kafka, FCM push", "Upcoming"),
        ("S8", "Wk 17–18", "AI Chatbot Phase 1", "FastAPI, RAG + ChromaDB, LangChain, property Q&A", "Upcoming"),
        ("S9", "Wk 19–20", "Advertising Engine", "Meta + Google APIs, Instagram→WhatsApp auto-sync", "Upcoming"),
        ("S10", "Wk 21–22", "Builder Module", "Builder portal, project management, material & labour", "Upcoming"),
        ("S11", "Wk 23–24", "Payment Gateway", "Razorpay + CCAvenue, booking, subscription plans", "Upcoming"),
        ("S12", "Wk 25–26", "AI Enhancements", "Price prediction ML, recommendations, fraud detection", "Upcoming"),
        ("S13", "Wk 27–28", "News + Branding", "Real estate news feed, agent/builder profiles", "Upcoming"),
        ("S14", "Wk 29–30", "Analytics Dashboard", "Custom BI, Mixpanel, GA4, campaign ROI tracker", "Upcoming"),
        ("S15", "Wk 31–32", "Performance & Security", "1M user load test, WAF, penetration testing", "Upcoming"),
        ("S16", "Wk 33–36", "Beta + UAT", "UAT with Mr. Upesh Kanade, SEO audit, soft launch", "Upcoming"),
        ("S17", "Wk 37–40", "Public Launch 🚀", "Marketing campaign, app store, monitoring, 24×7 support", "Upcoming"),
    ]

    status_cfg = {
        "Done":        ("✅", "#16a34a", "#f0fdf4"),
        "In Progress": ("🔄", "#1a73e8", "#eff6ff"),
        "Upcoming":    ("⏳", "#9ca3af", "#f9fafb"),
    }

    for sprint in sprints:
        code, weeks, title, deliverables, status = sprint
        icon, color, bg = status_cfg[status]
        st.markdown(f"""
        <div style="background:{bg}; border-radius:12px; padding:14px 18px; margin-bottom:10px;
                    border-left:5px solid {color}; display:flex; justify-content:space-between; align-items:center;">
            <div style="flex:1;">
                <div style="display:flex; align-items:center; gap:10px;">
                    <span style="background:{color}; color:white; border-radius:8px; padding:2px 10px;
                                 font-size:0.78rem; font-weight:700;">{code}</span>
                    <span style="color:#374151; font-size:0.8rem;">{weeks}</span>
                    <strong style="font-size:0.95rem; color:#0f2027;">{title}</strong>
                </div>
                <div style="color:#555; font-size:0.82rem; margin-top:6px; margin-left:4px;">{deliverables}</div>
            </div>
            <div style="text-align:right; min-width:100px;">
                <span style="font-size:1.2rem;">{icon}</span>
                <div style="color:{color}; font-size:0.78rem; font-weight:700;">{status}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Agile Ceremonies:**")
    ceremonies = [
        ("📅 Daily Stand-up", "15 min every morning — blockers, progress, plan"),
        ("🗓️ Sprint Planning", "Every 2 weeks — team commits to sprint backlog"),
        ("🎯 Sprint Review", "Demo to **Mr. Upesh Kanade Sir** at end of every sprint"),
        ("🔁 Retrospective", "Team discusses improvements after every sprint"),
        ("📋 Backlog Grooming", "Weekly — product owner refines & prioritizes user stories"),
    ]
    for title, detail in ceremonies:
        st.markdown(f"- **{title}**: {detail}")

    st.markdown("""
    **Tools:** Jira · GitHub · Confluence · Slack · Figma · Notion
    """)

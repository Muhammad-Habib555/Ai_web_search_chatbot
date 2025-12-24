import streamlit as st
import requests

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="AI Chatbot Agents | Muhammad Habib",
    page_icon="🤖",
    layout="wide"
)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #00eaff;
}

.card {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.35);
    margin-bottom: 20px;
}

.response-box {
    background: linear-gradient(135deg, #141e30, #243b55);
    padding: 25px;
    border-radius: 18px;
    border-left: 6px solid #00eaff;
    font-size: 17px;
}

.stButton button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    border-radius: 14px;
    font-size: 16px;
    padding: 10px 26px;
    border: none;
    font-weight: bold;
}

.sidebar-title {
    font-size: 22px;
    font-weight: 700;
    color: #00eaff;
}
</style>
""", unsafe_allow_html=True)

# ------------------ SIDEBAR ------------------
st.sidebar.markdown("<div class='sidebar-title'>🤖 AI Chatbot Platform</div>", unsafe_allow_html=True)
st.sidebar.markdown("**Created by Muhammad Habib**")
page = st.sidebar.radio(
    "📍 Navigate",
    ["🏠 Home", "🤖 Chat Agent", "📊 Insights", "⚙️ Settings"]
)

# ------------------ CONSTANTS ------------------
API_URL = "http://127.0.0.1:8000/chat"
MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"]
MODEL_NAMES_OPENAI = ["gpt-4o-mini"]

# =================================================
# 🏠 HOME PAGE
# =================================================
if page == "🏠 Home":
    st.markdown("<div class='main-title'>AI Chatbot Agents</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>🚀 Project Overview</h3>
    This platform allows you to create <b>intelligent AI agents</b> powered by  
    <b>LangGraph + FastAPI + Streamlit</b> with real-time data using <b>Tavily</b>.
    </div>

    <div class="card">
    <h3>🧠 Core Capabilities</h3>
    ✅ Custom system prompts  
    ✅ Groq & OpenAI models  
    ✅ Real-time web intelligence  
    ✅ Scalable agent architecture  
    ✅ Beautiful UI & UX
    </div>

    <div class="card">
    <h3>🔗 Architecture</h3>
    <pre>
    Streamlit UI
         ↓
    FastAPI Backend
         ↓
    LangGraph Agents
         ↓
    Tavily (Live Web Data)
    </pre>
    </div>
    """, unsafe_allow_html=True)

# =================================================
# 🤖 CHAT AGENT PAGE
# =================================================
elif page == "🤖 Chat Agent":
    st.markdown("<div class='main-title'>🤖 AI Chat Agent</div>", unsafe_allow_html=True)

    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        system_prompt = st.text_area(
            "🧠 Define Agent Personality",
            placeholder="You are a professional AI assistant...",
            height=80
        )

        provider = st.radio("🔌 Select Provider", ["Groq", "OpenAI"], horizontal=True)

        selected_model = st.selectbox(
            "📦 Select Model",
            MODEL_NAMES_GROQ if provider == "Groq" else MODEL_NAMES_OPENAI
        )

        allow_web_search = st.checkbox("🌐 Enable Real-Time Web Search (Tavily)")

        user_query = st.text_area(
            "💬 Ask Your Question",
            height=160,
            placeholder="Ask anything..."
        )

        st.markdown("</div>", unsafe_allow_html=True)

    if st.button("🚀 Ask Agent"):
        if not user_query.strip():
            st.warning("Please enter a question.")
        else:
            payload = {
                "model_name": selected_model,
                "model_provider": provider,
                "system_prompt": system_prompt,
                "messages": [user_query],
                "allow_search": allow_web_search,
            }

            with st.spinner("🤖 Agent is thinking..."):
                response = requests.post(API_URL, json=payload, timeout=60)

            if response.status_code == 200:
                data = response.json()
                st.markdown("<div class='response-box'>", unsafe_allow_html=True)
                st.markdown("### ✅ Agent Response")
                st.markdown(data["response"])
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.error("Backend error. Make sure FastAPI is running.")

# =================================================
# 📊 INSIGHTS PAGE
# =================================================
elif page == "📊 Insights":
    st.markdown("<div class='main-title'>📊 AI Insights</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>🧠 Model Intelligence</h3>
    <ul>
        <li><b>LLaMA 3.3</b> → Reasoning + Speed</li>
        <li><b>Mixtral</b> → Long context handling</li>
        <li><b>GPT-4o-mini</b> → Accuracy & reliability</li>
    </ul>
    </div>

    <div class="card">
    <h3>🌐 Tavily Real-Time Search</h3>
    Fetches:
    <ul>
        <li>Live news</li>
        <li>Current market data</li>
        <li>Up-to-date facts</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

# =================================================
# ⚙️ SETTINGS PAGE
# =================================================
elif page == "⚙️ Settings":
    st.markdown("<div class='main-title'>⚙️ Settings & Customization</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    <h3>🎨 UI Customization</h3>
    Modify gradients, colors, animations directly inside Streamlit CSS.
    </div>

    <div class="card">
    <h3>🔐 Security</h3>
    API keys are stored safely using <code>.env</code>  
    Backend is isolated and production ready.
    </div>
    """, unsafe_allow_html=True)

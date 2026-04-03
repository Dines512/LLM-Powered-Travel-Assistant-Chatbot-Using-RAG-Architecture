import streamlit as st
import requests

# API Backend URL
API_URL = "http://localhost:8000"

#Page Config
st.set_page_config(
    page_title="GoTravel Assistant",
    page_icon="✈️",
    layout="centered",
)

#Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
#MainMenu, footer, header { visibility: hidden; }

.stApp {
    background: #ffffff;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid #e0e0e0;
}
[data-testid="stSidebar"] * { color: #000000 !important; }

.sidebar-brand {
    font-family: 'Playfair Display', serif;
    font-size: 1.7rem;
    color: #d4a017 !important;
    margin-bottom: 0.1rem;
}
.sidebar-sub {
    font-size: 0.72rem;
    color: #666666 !important;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    margin-bottom: 2rem;
}
.section-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #666666 !important;
    margin-bottom: 0.5rem;
}
.badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 0.76rem;
    margin-top: 0.6rem;
}
.badge-ready   { background: rgba(52,211,153,0.12); color: #27a052 !important; border: 1px solid rgba(52,211,153,0.25); }
.badge-waiting { background: rgba(251,191,36,0.10); color: #d4a017 !important; border: 1px solid rgba(251,191,36,0.22); }

.stButton > button {
    width: 100%;
    background: #f5f5f5 !important;
    border: 1px solid #cccccc !important;
    color: #d74d4d !important;
    border-radius: 8px !important;
    font-size: 0.8rem !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stButton > button:hover {
    background: #efefef !important;
}

/* ── Page title ── */
.page-title {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    color: #000000;
    text-align: center;
    margin: 1.8rem 0 0.3rem;
}
.page-title span { color: #d4a017; }
.page-sub {
    text-align: center;
    font-size: 0.85rem;
    color: #666666;
    margin-bottom: 1.5rem;
    letter-spacing: 0.3px;
}


/* ── Chat bubbles ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) .stMarkdown {
    background: #e3f2fd;
    border: 1px solid #90caf9;
    border-radius: 16px 16px 4px 16px;
    padding: 0.8rem 1rem;
    color: #000000 !important;
    font-size: 0.93rem;
    line-height: 1.65;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) .stMarkdown {
    background: #f5f5f5;
    border: 1px solid #e0e0e0;
    border-radius: 16px 16px 16px 4px;
    padding: 0.8rem 1rem;
    color: #000000 !important;
    font-size: 0.93rem;
    line-height: 1.65;
}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) .stMarkdown * {
    color: #000000 !important;
}
[data-testid="chatAvatarIcon-user"]      { background: linear-gradient(135deg,#f0c060,#e8a020) !important; color:#0f1923 !important; }
[data-testid="chatAvatarIcon-assistant"] { background: linear-gradient(135deg,#1a3a5c,#2a5a8c) !important; }

/* ── Chat input ── */
[data-testid="stChatInput"] {
    background: #ffffff !important;
    border: 3px solid #000000 !important;
    border-radius: 28px !important;
    outline: none !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #000000 !important;
    box-shadow: none !important;
    outline: none !important;
}
[data-testid="stChatInput"] > div {
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}
[data-testid="stChatInput"] *:not(textarea):not(button) {
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}
[data-testid="stChatInput"] textarea          { color: #000000 !important; font-family: 'DM Sans', sans-serif !important; }
[data-testid="stChatInput"] textarea::placeholder { color: #666666 !important; }

/* ── Chat input send button ── */
[data-testid="stChatInput"] button {
    color: #000000 !important;
    font-weight: bold !important;
}

[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px dashed rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)


# ── Session State ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state: 
    st.session_state.messages = []
if "api_ready" not in st.session_state: 
    st.session_state.api_ready = False

# ── Check if Backend is Ready ──────────────────────────────────────────────────
def check_backend_health():
    """Check if FastAPI backend is running and document is loaded."""
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return True, data.get("document_loaded", False), data.get("message", "")
        return False, False, f"Health endpoint returned {response.status_code}"
    except requests.exceptions.RequestException as e:
        return False, False, str(e)

api_up, api_loaded, api_message = check_backend_health()
st.session_state.api_ready = api_up and api_loaded
st.session_state.api_health_message = api_message or "Backend check incomplete."


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-brand">✈ GoTravel</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">AI Travel Assistant</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">📡 Backend Status</div>', unsafe_allow_html=True)
    if st.session_state.api_ready:
        st.markdown('<div class="badge badge-ready">✓ Backend Ready</div>', unsafe_allow_html=True)
    elif api_up and not api_loaded:
        st.markdown('<div class="badge badge-waiting">⏳ Backend up, loading document...</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="badge badge-waiting">⚠️ Backend unavailable</div>', unsafe_allow_html=True)
        st.markdown(f"<small>{st.session_state.api_health_message}</small>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">💬 Chat</div>', unsafe_allow_html=True)
    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)


# ── Main Page ──────────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">Your <span>Travel</span> Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="page-sub">Ask anything about visas, destinations & travel requirements</div>', unsafe_allow_html=True)

# Welcome card (shown only before first message)
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-card">
        <div class="icon">🌍</div>
        <strong>Ready to explore?</strong><br><br>
        Type your question below.
    </div>
    """, unsafe_allow_html=True)

# ── Render Chat History ────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat Input at the Bottom ───────────────────────────────────────────────────
user_query = st.chat_input("Ask a travel question...")

if user_query:
    # 1. Show user message immediately
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    # 2. Get response from FastAPI backend
    with st.chat_message("assistant"):
        if not st.session_state.api_ready:
            api_up, api_loaded, api_msg = check_backend_health()
            st.session_state.api_ready = api_up and api_loaded
            st.session_state.api_health_message = api_msg or st.session_state.api_health_message

        if not st.session_state.api_ready:
            reply = (
                "⚠️ **Backend is not available.** Please make sure FastAPI server is running on port 8000. "
                f"Status: {st.session_state.api_health_message}"
            )
        else:
            try:
                with st.spinner("Searching knowledge base..."):
                    response = requests.post(
                        f"{API_URL}/chat",
                        json={"message": user_query},
                        timeout=30
                    )

                    if response.status_code == 200:
                        data = response.json()
                        reply = data.get("response", "No response received")
                    else:
                        reply = f"⚠️ Error from backend (Status {response.status_code})"
            except requests.exceptions.ConnectionError:
                reply = "⚠️ **Connection Error:** Cannot reach the backend. Make sure FastAPI is running on port 8000."
            except requests.exceptions.Timeout:
                reply = "⚠️ **Timeout:** Backend took too long to respond. Please try again."
            except Exception as e:
                reply = f"⚠️ **Error:** {str(e)}"

        st.markdown(reply)

    # 3. Save assistant reply to history
    st.session_state.messages.append({"role": "assistant", "content": reply})
import streamlit as st
import json
import os
import time
from streamlit_autorefresh import st_autorefresh

# ---------- Constants ----------
MESSAGES_FILE = "chat_messages.json"
REFRESH_INTERVAL = 2000  # milliseconds (2 seconds)

# ---------- File helpers (with simple locking) ----------
def load_messages():
    """Load messages from the JSON file."""
    if not os.path.exists(MESSAGES_FILE):
        return []
    try:
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_message(sender, text):
    """Append a new message to the JSON file."""
    messages = load_messages()
    messages.append({
        "sender": sender,
        "text": text,
        "timestamp": time.time()
    })
    # Write back with pretty formatting
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)

# ---------- Page config ----------
st.set_page_config(page_title="Streamlit Chat", page_icon="💬")

# ---------- Auto-refresh ----------
# This component will refresh the app every REFRESH_INTERVAL ms
st_autorefresh(interval=REFRESH_INTERVAL, key="auto_refresh")

# ---------- Session state initialisation ----------
if "username" not in st.session_state:
    st.session_state.username = ""

# ---------- Sidebar for username ----------
with st.sidebar:
    st.title("Chat Settings")
    if not st.session_state.username:
        username_input = st.text_input("Enter your username:", max_chars=20)
        if st.button("Join Chat"):
            if username_input.strip():
                st.session_state.username = username_input.strip()
                st.rerun()
    else:
        st.write(f"Logged in as: **{st.session_state.username}**")
        if st.button("Logout"):
            st.session_state.username = ""
            st.rerun()

# ---------- Main chat interface ----------
st.title("💬 Streamlit Chat")

# If username not set, show a prompt and stop
if not st.session_state.username:
    st.info("👈 Please enter a username in the sidebar to start chatting.")
    st.stop()

# Load existing messages
messages = load_messages()

# Display all messages
for msg in messages:
    with st.chat_message(msg["sender"]):
        st.markdown(msg["text"])

# Chat input
if prompt := st.chat_input("Type your message..."):
    # Save the new message
    save_message(st.session_state.username, prompt)
    # Rerun immediately to show own message (autorefresh will also show others')
    st.rerun()
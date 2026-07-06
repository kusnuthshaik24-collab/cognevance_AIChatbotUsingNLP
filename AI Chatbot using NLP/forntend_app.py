import streamlit as st
import requests
import uuid

st.set_page_config(page_title="AI Chat Interface", page_icon="💬", layout="centered")

# Target backend API address configuration URL
BACKEND_API_URL = "http://127.0.0.1:5000/chat"

# --- SESSION STATE INITIALIZATION ---
# 'all_chats' stores all historical distinct user conversation session rooms
if "all_chats" not in st.session_state:
    st.session_state.all_chats = {}

# 'current_chat_id' references which chat room is open right now
if "current_chat_id" not in st.session_state:
    # Initialize a default starting chat
    default_id = str(uuid.uuid4())
    st.session_state.all_chats[default_id] = {
        "title": "Chat 1",
        "history": []
    }
    st.session_state.current_chat_id = default_id

# --- SIDEBAR INTERFACE (NEW CHAT & HISTORY) ---
with st.sidebar:
    st.title("💬 Navigation & History")
    
    # ➕ Create a New Chat Button
    if st.button("➕ New Chat", use_container_width=True):
        new_id = str(uuid.uuid4())
        chat_count = len(st.session_state.all_chats) + 1
        st.session_state.all_chats[new_id] = {
            "title": f"Chat {chat_count}",
            "history": []
        }
        st.session_state.current_chat_id = new_id
        st.rerun()
        
    st.markdown("---")
    st.subheader("Recent Conversations")
    
    # Render past conversations as buttons for simple sidebar switching
    for chat_id, chat_info in list(st.session_state.all_chats.items()):
        # Highlight active conversation room selection
        button_type = "primary" if chat_id == st.session_state.current_chat_id else "secondary"
        
        if st.button(chat_info["title"], key=chat_id, use_container_width=True, type=button_type):
            st.session_state.current_chat_id = chat_id
            st.rerun()

# --- MAIN CONVERSATION INTERFACE DISPLAY ---
active_id = st.session_state.current_chat_id
current_chat = st.session_state.all_chats[active_id]

st.title("💬 Client AI Chatbot Interface")
st.caption(f"Currently viewing: **{current_chat['title']}**")
st.write("This interface communicates dynamically with our Flask Core NLP Backend API Engine.")
st.markdown("---")

# Render active session's message tracking lists
for chat in current_chat["history"]:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])

# --- CAPTURE USER INPUT ---
if user_prompt := st.chat_input("Send a message to the AI bot..."):
    
    # 1. Immediately render and save the user's message
    with st.chat_message("user"):
        st.markdown(user_prompt)
    current_chat["history"].append({"role": "user", "content": user_prompt})
    
    # 2. Check if this is the very first message to handle sidebar titling later
    is_first_message = len(current_chat["history"]) == 1

    # 3. Forward prompt text AND previous chat history to Backend API via POST request
    try:
        payload = {
            "message": user_prompt,
            "history": current_chat["history"][:-1]  # Sends the full conversation context minus the latest duplicate
        }
        response = requests.post(BACKEND_API_URL, json=payload)
        
        if response.status_code == 200:
            api_data = response.json()
            bot_reply = api_data.get("response", "No readable reply received.")
        else:
            bot_reply = f"Error: Backend returned HTTP Status Code {response.status_code}."
            
    except requests.exceptions.ConnectionError:
        bot_reply = "Connection Error: Unable to reach the Flask backend API. Is it running on port 5000?"

    # 4. Render and save the bot's reply
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
    current_chat["history"].append({"role": "assistant", "content": bot_reply})
    
    # 5. Update title and rerun ONLY after the conversation exchange is fully saved
    if is_first_message:
        snippet = user_prompt[:18] + "..." if len(user_prompt) > 18 else user_prompt
        current_chat["title"] = f"🔍 {snippet}"
        st.rerun()
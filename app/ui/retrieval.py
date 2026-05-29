import streamlit as st
import requests

# Backend URL
BACKEND_URL = "http://localhost:8000/chat"

st.set_page_config(page_title="ChatGPT UI", page_icon="🤖", layout="wide")

st.title("🤖 Chatbot")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Type your message...")

# Send message
if user_input:
      # Add user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )    

    with st.chat_message("user"):
        st.markdown(user_input) 

    # Call backend
    response = requests.post(
        BACKEND_URL,
        json={"messages": st.session_state.messages}
    )
    bot_reply = response.json()["response"]

    # Save response
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

    # Display response
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
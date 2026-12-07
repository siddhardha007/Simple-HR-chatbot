# a simple chartbot using streamlit for the front end and openai for the backend
import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

a_api_key = os.getenv("API_KEY")

client = OpenAI(api_key=a_api_key)



st.title("Human Resource(HR) Chatbot")

# Step 1: create a list to remember the chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Step 2: show old messages as chat bubbles
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Step 3: chat box at the bottom
user_input = st.chat_input("Type your message here...")

if user_input:
    # Step 4: show and save the user's message
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Step 5: get the bot's reply, then show and save it
    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions="You are a helpful assistant. if user asks for a out of topic question means not related to HR, please redirect them to the main topic.",
        input=st.session_state.messages,
        temperature=0.5,
    )
    bot_reply = response.output_text

    with st.chat_message("assistant"):
        st.write(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
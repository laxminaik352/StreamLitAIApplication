'''import streamlit as st

"""
Use what you're learned to create a simple app that asks for
user input (name, age, favorite number) and dynamically displays the results
"""
st.title("User Info Form")

name = st.text_input("Enter your name")
age = st.slider("Select your age", 0, 100)
favorite_number = st.text_input("Enter your favorite number")

if st.button("Submit!"):
    st.write(f"Hello, {name}! You are {age} years old, your favorite number is {favorite_number}")'''

import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

st.set_page_config(page_title="OpenRouter AI Chatbot", page_icon="🤖")
st.title("🤖 OpenRouter AI Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=st.session_state.messages
        )

        answer = response.choices[0].message.content

    except Exception as e:
        answer = f"❌ Error: {e}"

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)



        
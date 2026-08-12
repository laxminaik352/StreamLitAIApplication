import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="My Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.markdown("""
<h1 style="text-align:center; color:#1E90FF;">
🤖 My Chatbot For Project
</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# -----------------------------
# Two Columns
# Left column is smaller
# -----------------------------
left, right = st.columns([0.7, 2.3], gap="large")

# ==================================================
# LEFT SIDE - CHATBOT SETTINGS
# ==================================================
with left:

    st.markdown("## ⚙️ Chatbot Settings")

    model = st.selectbox(
        "Choose Model",
        [
            "openai/gpt-4o-mini",
            "openai/gpt-4.1-mini"
        ]
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1
    )

    max_tokens = st.slider(
        "Maximum Tokens",
        min_value=50,
        max_value=500,
        value=200,
        step=10
    )

# ==================================================
# RIGHT SIDE - PROMPT & RESPONSE
# ==================================================
with right:

    st.markdown("## 💬 Prompt")

    # Smaller prompt box
    prompt = st.text_area(
        "Enter your prompt",
        height=110,
        placeholder="Ask me anything..."
    )

    if st.button("🚀 Generate Text", use_container_width=True):

        if prompt.strip():

            with st.spinner("Generating response..."):

                try:
                    response = client.chat.completions.create(
                        model=model,
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=temperature,
                        max_tokens=max_tokens
                    )

                    answer = response.choices[0].message.content

                    st.success("✅ Response Generated Successfully!")

                    st.markdown("### 🤖 AI Response")

                    st.markdown(
                        f"""
                        <div style="
                            background-color:#F5F5F5;
                            padding:15px;
                            border-radius:10px;
                            border-left:5px solid #1E90FF;
                            color:black;
                            font-size:16px;
                        ">
                        {answer}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                except Exception as e:
                    st.error(f"❌ Error: {e}")

        else:
            st.warning("⚠️ Please enter a prompt.")
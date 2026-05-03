# ==================================================
# AI CAPTION & HASHTAG GENERATOR
# TONE TAKEN FROM USER INPUT TEXT
# ==================================================

import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Caption & Hashtag Generator",
    page_icon="📱"
)

st.title("📱 AI Caption & Hashtag Generator")

# ----------------------------------------
# API CLIENT
# ----------------------------------------
client = OpenAI(
    api_key=st.secrets["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

# ----------------------------------------
# SIDEBAR
# ----------------------------------------
platform = st.sidebar.selectbox(
    "Choose Platform",
    ["Instagram", "Reels", "YouTube Shorts", "Facebook", "LinkedIn"]
)

caption_length = st.sidebar.selectbox(
    "Choose Length",
    ["Short", "Medium", "Long"]
)

# ----------------------------------------
# INPUTS
# ----------------------------------------
topic = st.text_input("Enter Topic / Product / Video Idea")

input_text = st.text_area(
    "Describe Mood / Tone / Style (Example: funny, luxury, emotional, bold, classy)",
    height=150
)

# ----------------------------------------
# BUTTON
# ----------------------------------------
if st.button("Generate Caption"):

    if not topic.strip():
        st.warning("Please enter topic")
        st.stop()

    # SYSTEM ROLE
    system_prompt = f"""
    Your name is Caption Buddy.

    You are an expert caption writer.

    Rules:
    1. Create caption for {platform}
    2. Caption length must be {caption_length}
    3. Understand tone from user's input text
    4. Generate engaging caption
    5. Add emojis if suitable
    6. Generate 15 relevant hashtags
    """

    # USER ROLE
    user_prompt = f"""
    Topic: {topic}

    User Tone Description:
    {input_text}

    Generate caption and hashtags based on this mood/style.
    """

    with st.spinner("Caption Buddy is creating..."):

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        result = response.choices[0].message.content

    st.subheader("📌 Generated Caption & Hashtags")
    st.write(result)
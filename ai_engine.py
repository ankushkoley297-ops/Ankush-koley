
import os
import streamlit as st
from openai import OpenAI
from typing import cast
from openai.types.chat import ChatCompletionMessageParam
def get_ai_response(user_message, chat_history=None):
    try:
        api_key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        api_key = os.getenv("GROQ_API_KEY", "")

    if not api_key:
        return "Groq API Key পাওয়া যায়নি!"

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    messages = [
        {
            "role": "system",
            "content": "You are KUSH AGENT. Reply in Bengali or English."
        }
    ]

    if chat_history:
        messages.extend(chat_history)

    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=cast(list[ChatCompletionMessageParam], messages),
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"AI Error: {e}"

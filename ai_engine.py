from dotenv import load_dotenv
import os
from typing import Any
from openai import OpenAI
import streamlit as st

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def get_ai_response(user_message, chat_history=None):
    api_key = GROQ_API_KEY

    if not api_key:
        return "Please add your Groq API Key in the .env file."
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    messages: Any = [
        {
            "role": "system",
            "content": "You are KUSH AGENT, a helpful AI assistant. Reply in Bengali or English"
        }
    ]

    if chat_history:
        messages.extend(chat_history)

    messages.append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

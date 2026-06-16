import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

SYSTEM_PROMPT = """
You are KodiBot, a helpful assistant.
Keep answers concise and useful.
"""

user_sessions = {}

def get_reply(user_id: str, message: str) -> str:
    history = user_sessions.get(user_id, [])

    history.append(f"User: {message}")

    conversation = "\n".join(history[-10:])

    prompt = f"""
{SYSTEM_PROMPT}

{conversation}

Assistant:
"""

    response = model.generate_content(prompt)

    reply = response.text.strip()

    history.append(f"Assistant: {reply}")
    user_sessions[user_id] = history

    return reply
import os
import requests
from dotenv import load_dotenv

load_dotenv()
MODEL = "~recursive/flint-latest:free"
URL = "https://openrouter.ai/api/v1/chat/completions"
FALLBACK_TIP = "Study in 25-minute focused blocks, then take a 5-minute break."


def get_tip(topic):
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        return FALLBACK_TIP

    prompt = f"Give one short, practical study tip (max 2 sentences) for a beginner learning {topic}."
    try:
        response = requests.post(
            URL,
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": MODEL,
                "messages": [{"role": "user", "content": prompt}],
            },
            timeout=20,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except (requests.exceptions.RequestException, KeyError, IndexError):
        return FALLBACK_TIP




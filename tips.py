import os
from dotenv import load_dotenv
load_dotenv()

FALLBACK_TIPS = {
    "default": "Study in 25-minute focused blocks, then take a 5-minute break.",
}

def get_tip(topic):
    key = os.environ.get("TIPS_API_KEY")
    if not key:
        return FALLBACK_TIPS["default"]
    return FALLBACK_TIPS["default"]

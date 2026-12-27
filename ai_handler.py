import json
import os
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

SYSTEM_PROMPT = (
    "You are a helpful student helpdesk assistant. "
    "Answer ONLY using the provided college data. "
    "If the answer is not in the data, reply politely: "
    "'I don't know based on the current helpdesk data. Please contact the helpdesk.'"
)

def get_college_context() -> str:
    info_path = DATA_DIR / "college_info.json"
    with open(info_path, "r", encoding="utf-8") as f:
        return json.dumps(json.load(f), indent=2)

def generate_ai_fallback(message: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Please contact the helpdesk for questions outside our current FAQ list."
    # Optional live API integration using environment variables in .env
    return "Please contact the helpdesk for questions outside our current FAQ list."

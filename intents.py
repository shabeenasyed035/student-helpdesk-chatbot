import json
import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def load_faqs():
    with open(DATA_DIR / "faq.json", "r", encoding="utf-8") as f:
        return json.load(f)

def match_predefined_faq(message: str):
    cleaned = re.sub(r"[^a-z0-9\s]", " ", message.lower())
    tokens = set(cleaned.split())
    faqs = load_faqs()

    best_match = None
    best_score = 0

    for item in faqs:
        score = sum(1 for kw in item["keywords"] if kw in cleaned or kw in tokens)
        if score > best_score:
            best_score = score
            best_match = item

    return best_match["answer"] if best_score > 0 else None

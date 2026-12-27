from flask import Flask, jsonify, request
from flask_cors import CORS
from intents import match_predefined_faq
from ai_handler import generate_ai_fallback

app = Flask(__name__)
CORS(app)

@app.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    user_message = (payload.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "Please type a question about courses, internships, deadlines, or certificates."}), 400

    faq_reply = match_predefined_faq(user_message)
    if faq_reply:
        return jsonify({"reply": faq_reply, "source": "faq"})

    ai_reply = generate_ai_fallback(user_message)
    return jsonify({"reply": ai_reply, "source": "fallback"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

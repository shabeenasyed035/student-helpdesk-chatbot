# AI Student Helpdesk Chatbot

## Overview
A hybrid web-based AI Student Helpdesk Chatbot built for **Skillinf Artificial Intelligence - Week 1** (due **2 Jan 2027**). It answers student questions across four categories: **Courses, Internships, Deadlines, and Certificates**, using keyword-matched FAQs and a grounded fallback message.

## One-Line Summary (AI, ML, Deep Learning & Generative AI)
AI is the broad goal of smart machines, ML learns patterns from data, Deep Learning uses multi-layer neural networks, and Generative AI creates new text, code, or media from prompts.

## Project Structure
- `frontend/`: `index.html`, `style.css`, `script.js`
- `backend/`: `app.py`, `intents.py`, `ai_handler.py`
- `data/`: `faq.json`, `college_info.json`
- `tests/`: `test_questions.md`
- `.env.example`: Environment variable template (never commit real `.env` keys)

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install flask flask-cors
   ```
2. Start the backend server:
   ```bash
   python backend/app.py
   ```
3. Open `frontend/index.html` in your browser and test the quick-reply buttons or type your own questions.

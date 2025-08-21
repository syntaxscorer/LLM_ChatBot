# Basic LLM Chatbot

A simple chatbot using FastAPI (backend), Streamlit (frontend), and OpenAI API.

## Setup
1. Copy `.env.example` to `.env` and add your OpenAI API key.
2. Install dependencies: `pip install -r requirements.txt`
3. Run backend: `uvicorn backend.main:app --reload`
4. Run frontend: `streamlit run frontend/app.py`

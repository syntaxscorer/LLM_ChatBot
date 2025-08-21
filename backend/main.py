# FastAPI backend entry point
from fastapi import FastAPI, HTTPException
from .services.llm_service import get_llm_response
from pydantic import BaseModel
import logging
import traceback

app = FastAPI()
logging.basicConfig(level=logging.INFO)

class ChatRequest(BaseModel):
    message: str
    provider: str = "openai"

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = get_llm_response(request.message, provider=request.provider)
        return {"response": response}
    except Exception as e:
        logging.error(f"Error in /chat: {e}")
        logging.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

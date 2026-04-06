import os
import json
from dotenv import load_dotenv

# Load environment variables from .env file before anything else
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from google_adk import Session, Runner
from agents import guru_agent

app = FastAPI(title="GitaMind ADK API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Since frontend uses Next.js server proxy now, this can be tight, but let's leave generic for local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    session_id: str
    message: str

# Simple in-memory session store
SESSIONS_STORE = {}

@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    # Initialize or fetch Session store
    if req.session_id not in SESSIONS_STORE:
        SESSIONS_STORE[req.session_id] = Session(session_id=req.session_id)
    
    session = SESSIONS_STORE[req.session_id]
    
    try:
        # Use ADK Runner to execute user message
        raw_response = await Runner.execute(
            session=session,
            agent=guru_agent,
            message=req.message
        )
        
        # Parse output ensuring it's valid JSON per instructions
        parsed_data = json.loads(raw_response)
        return parsed_data
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

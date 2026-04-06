import asyncio
import random
from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    user_id: str = "anonymous"

class ChatResponse(BaseModel):
    reply: str
    agent_id: str

# Mock responses simulating Vedic wisdom combined with scheduling/burnout advice
MOCK_RESPONSES = [
    "You have been working continuously for 3 hours. According to the Bhagavad Gita, 'Yoga is the journey of the self, through the self, to the self.' Take a moment to step back and detach from the immediate results.",
    "Your schedule seems packed today. The Gita teaches us to act purely, without being attached to the fruits of action. May I suggest rescheduling your 4 PM meeting to ensure balanced action?",
    "I notice signs of exhaustion in your task pacing. Remember, Arjuna needed guidance to see clearly when overwhelmed. Let me summarize your priority items and defer the rest until tomorrow.",
    "Perform your duty equanimously, O Arjuna, abandoning all attachment to success or failure. Let's break down your current task into three smaller, manageable phases."
]

@router.post("/chat", response_model=ChatResponse)
async def chat_with_agent(request: ChatRequest):
    \"\"\"
    Mock endpoint simulating the Google Agent Development Kit processing a user query.
    \"\"\"
    # Simulate processing delay
    await asyncio.sleep(1.5)
    
    # Generate mock response
    reply = random.choice(MOCK_RESPONSES)
    
    return ChatResponse(
        reply=f"Mock Agent: {reply}",
        agent_id="gitamind-adk-mock-v1"
    )

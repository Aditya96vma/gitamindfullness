import os
import json
from dotenv import load_dotenv

# Load environment variables from .env file before anything else
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from google.adk.agents.llm_agent import LlmAgent
from agents import gitamind_pipeline_agent, workspace_toolset
from mock_pipeline import execute_mock_pipeline

app = FastAPI(title="GitaMind ADK API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    session_id: str
    message: str
    use_mock: bool = True

class JournalRequest(BaseModel):
    framework: str
    inputs: dict

# Instantiate services explicitly
session_service = InMemorySessionService()
adk_runner = Runner(agent=gitamind_pipeline_agent, app_name="GitaMind", session_service=session_service)

# Synthesis Agent for Journaling
synthesis_agent = LlmAgent(
    name="JournalSynthesisAgent",
    model="gemini-flash-lite-latest",
    instruction="""You are a journaling assistant. 
    Take the provided structured inputs (Action and Outcome) and weave them into a beautiful, 
    first-person meditative journal entry in a Google Doc. 
    Use the 'save_journal_doc' tool to save the resulting story.
    Tone: Philosophical, Vedic, grounded, and empowering. 
    Example: 'Today I focus on [Action]. I recognize [Outcome] as external and surrender it.'""",
    tools=[workspace_toolset]
)
synthesis_runner = Runner(agent=synthesis_agent, app_name="GitaMindSynthesis", session_service=session_service)

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        if req.use_mock:
            return execute_mock_pipeline(req.session_id, req.message)
            
        # Wrap user input into a GenAI Content part
        user_message = types.Content(role="user", parts=[types.Part.from_text(text=req.message)])
        
        # We process the event stream from the ADK Runner
        # (This executes Supervisor -> Sarthi -> Guru sequentially because we used SequentialAgent)
        final_text = ""
        
        # Use the runner's session service directly with keyword arguments
        # Explicitly check for None because get_session_sync does not raise on missing sessions
        session = adk_runner.session_service.get_session_sync(app_name="GitaMind", user_id="default_user", session_id=req.session_id)
        if session is None:
            print(f"[{req.session_id}] Session not found, creating new session.")
            adk_runner.session_service.create_session_sync(app_name="GitaMind", user_id="default_user", state={}, session_id=req.session_id)
            
        print(f"[{req.session_id}] Executing REAL ADK pipeline for message: {req.message}")
        for event in adk_runner.run(user_id="default_user", session_id=req.session_id, new_message=user_message):
            # ONLY capture text from the GuruAgent to prevent JSON contamination from sub-agents
            if getattr(event, "author", None) == "GuruAgent" and getattr(event, "content", None) and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        final_text += part.text
                        
            # If we hit an error
            if getattr(event, "error_message", None):
                print(f"ADK Event Error: {event.error_message}")
                
        print(f"ADK Execution Stream Finished. Raw Output: {final_text[:100]}...")
        
        # Defensive Parsing: Handle code blocks or raw JSON
        if not final_text.strip():
            raise HTTPException(status_code=500, detail="Agent returned an empty response.")
            
        cleaned_text = final_text.strip()
        if "```json" in cleaned_text:
            cleaned_text = cleaned_text.split("```json")[1].split("```")[0]
        elif "```" in cleaned_text:
            cleaned_text = cleaned_text.split("```")[1].split("```")[0]
            
        try:
            parsed_data = json.loads(cleaned_text.strip())
            return parsed_data
        except json.JSONDecodeError:
            # Fallback for when LLM emits text + JSON or malformed JSON
            print(f"JSON Parsing Error. Raw Text: {cleaned_text}")
            return {
                "chat_response": cleaned_text,
                "journal_framework_type": "saksi",
                "ui_color_palette": "deep_slate",
                "ui_audio_texture": "silence"
            }
        
    except Exception as e:
        print(f"Pipeline Execution Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/journal")
async def journal_endpoint(req: JournalRequest):
    try:
        # Construct the synthesis prompt from inputs
        action = req.inputs.get("action", "")
        outcome = req.inputs.get("outcome", "")
        
        prompt = f"FRAMEWORK: Karma-Phala Split\nACTION (Mortal Effort): {action}\nOUTCOME (Divine Fruit): {outcome}\n\nPlease synthesize and save this to my journal doc."
        
        user_message = types.Content(role="user", parts=[types.Part.from_text(text=prompt)])
        
        # Create a ephemeral session for synthesis using the specific runner service with keyword arguments
        session_id = f"journal_{os.urandom(4).hex()}"
        synthesis_runner.session_service.create_session_sync(app_name="GitaMindSynthesis", user_id="default_user", state={}, session_id=session_id)
        
        print(f"[JOURNAL] Synthesizing entry for framework: {req.framework}")
        results = []
        for event in synthesis_runner.run(user_id="default_user", session_id=session_id, new_message=user_message):
            if getattr(event, "content", None) and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        results.append(part.text)
        
        return {"status": "success", "synthesis": " ".join(results)}
    except Exception as e:
        print(f"Error in journal endpoint: {e}")
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

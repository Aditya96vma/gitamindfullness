import os
from dotenv import load_dotenv
load_dotenv()

from agents import gitamind_pipeline_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

def test_pipeline():
    session_service = InMemorySessionService()
    runner = Runner(agent=gitamind_pipeline_agent, app_name="TestApp", session_service=session_service)
    
    session = session_service.get_session_sync(app_name="TestApp", user_id="demo", session_id="test_1")
    if session is None:
        session_service.create_session_sync(app_name="TestApp", user_id="demo", state={}, session_id="test_1")
    
    msg = types.Content(role="user", parts=[types.Part.from_text(text="I am overwhelmed.")])
    
    print("Starting pipeline...")
    for event in runner.run(user_id="demo", session_id="test_1", new_message=msg):
        # Print event type and source agent if available
        src = getattr(event, "agent_name", "Unknown")
        print(f"\n[EVENT from {src}] Type: {type(event).__name__}")
        if getattr(event, "content", None) and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    print(f"TEXT: {part.text[:100]}...")
        if getattr(event, "error_message", None):
            print(f"ERROR: {event.error_message}")

if __name__ == "__main__":
    test_pipeline()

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
    for event in runner.run(user_id="demo", session_id="test_1", new_message=msg):
        print(f"\n[EVENT] attrs: {dir(event)}")
        # Check for specific attributes we might want
        for attr in ['agent_name', 'name', 'source', 'sender']:
            if hasattr(event, attr):
                print(f"  {attr}: {getattr(event, attr)}")
        if getattr(event, 'content', None):
             print(f"  content present")
if __name__ == "__main__":
    test_pipeline()

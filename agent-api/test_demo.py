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
    msg = types.Content(role="user", parts=[types.Part.from_text(text="I am extremely overwhelmed with outcome anxiety related to my impending project deadline. I don't know what to do.")])
    
    print("Sending message to GitaMind Pipeline...")
    final_text = ""
    for event in runner.run(user_id="demo", session_id="test_1", new_message=msg):
        # ONLY capture text from the GuruAgent to prevent JSON contamination from sub-agents
        if getattr(event, "author", None) == "GuruAgent" and getattr(event, "content", None) and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    final_text += part.text
        if getattr(event, "error_message", None):
            print("ERROR", event.error_message)

    print("\n==== FINAL PIPELINE OUTPUT ====\n")
    print(final_text)

if __name__ == "__main__":
    test_pipeline()

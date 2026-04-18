import asyncio
from google.genai import types
from google.adk.runners import Runner
from google.adk.agents.llm_agent import LlmAgent
from google.adk.sessions import InMemorySessionService

agent = LlmAgent(name="SimpleAgent", model="gemini-2.5-flash", instruction="Say hello!")
session_service = InMemorySessionService()

async def test():
    try:
        session = await session_service.create_session(app_name="TestApp", user_id="demo", state={}, session_id="test_session")
        print("Session explicitly created! ID:", session.id)
    except Exception as e:
        print("Create session failed:", e)

    runner = Runner(agent=agent, app_name="TestApp", session_service=session_service)
    
    msg = types.Content(role="user", parts=[types.Part.from_text(text="Hi")])
    for _ in runner.run(user_id="demo", session_id="test_session", new_message=msg): pass
    print("Runner success for test_session!")

asyncio.run(test())

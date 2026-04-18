from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.agents.llm_agent import LlmAgent

agent = LlmAgent(name="Test", model="test")
svc = InMemorySessionService()
runner = Runner(agent=agent, app_name="App", session_service=svc)

session = svc.create_session_sync(app_name="App", user_id="u1", state={}, session_id="s1")
print(f"Created session: {session.id}")
print(f"Service session keys: {svc._sessions.keys()}")

# Check if Runner can find it
import asyncio
async def check():
    try:
        found = await runner.session_service.get_session(app_name="App", session_id="s1")
        print(f"Found session via runner service: {found.id if found else 'None'}")
    except Exception as e:
        print(f"Error checking: {e}")

asyncio.run(check())

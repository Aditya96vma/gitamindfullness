from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.agents.llm_agent import LlmAgent

agent = LlmAgent(name="Test", model="test")
svc = InMemorySessionService()
runner = Runner(agent=agent, app_name="App", session_service=svc)

session = svc.create_session_sync(app_name="App", user_id="u1", state={}, session_id="s1")
print(f"Created session: {session.id}")
print(f"Attributes on svc: {dir(svc)}")

import asyncio
async def check():
    found = await svc.get_session(app_name="App", session_id="s1")
    print(f"Found session (App, s1): {found.id if found else 'None'}")
    
    # Try different app name
    found2 = await svc.get_session(app_name="WRONG", session_id="s1")
    print(f"Found session (WRONG, s1): {found2.id if found2 else 'None'}")

asyncio.run(check())

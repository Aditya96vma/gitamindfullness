from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.agents.llm_agent import LlmAgent
from google.adk.sessions import SessionKey

agent = LlmAgent(name="Test", model="test")
svc = InMemorySessionService()

# Create session
session = svc.create_session_sync(app_name="App", user_id="u1", state={}, session_id="s1")
print(f"Session created. ID: {session.id}, User: {session.user_id}")

# Inspect keys
# InMemorySessionService stores sessions in a list or dict?
# In dir(svc) we saw 'sessions'
if hasattr(svc, 'sessions'):
    print(f"svc.sessions: {svc.sessions}")
    if isinstance(svc.sessions, dict):
        for k in svc.sessions.keys():
            print(f"Key: {k}, type: {type(k)}")
            # Try to see attributes of key if it's an object
            try:
                print(f"Key fields: {dir(k)}")
                print(f"Key values: app_name={getattr(k, 'app_name', 'N/A')}, session_id={getattr(k, 'session_id', 'N/A')}, user_id={getattr(k, 'user_id', 'N/A')}")
            except: pass


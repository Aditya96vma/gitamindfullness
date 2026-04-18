import sys
from google.adk.runners import InMemoryRunner
from google.adk.agents.llm_agent import LlmAgent
from google.genai import types

agent = LlmAgent(name="SimpleAgent", model="gemini-2.5-flash", instruction="Say hello!")
runner = InMemoryRunner(agent=agent, app_name="TestApp")

msg = types.Content(role="user", parts=[types.Part.from_text(text="Hi")])

# According to Java docs, we must create a session first?
# Wait, let's see what happens if we just run
try:
    for e in runner.run(user_id="test_user", session_id="test_session", new_message=msg): pass
    print("Success without creating session!")
except Exception as e:
    print(f"Failed: {type(e).__name__} - {e}")
    if "SessionNotFoundError" in str(type(e)):
        # let's try creating it
        import asyncio
        async def make_session():
            return await runner.session_service.create_session("TestApp", "test_user", state={}, session_id="test_session")
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                print("Event loop running")
            else:
                loop.run_until_complete(make_session())
            for e in runner.run(user_id="test_user", session_id="test_session", new_message=msg): pass
            print("Success AFTER creating session!")
        except Exception as e2:
            print(f"Failed again: {e2}")

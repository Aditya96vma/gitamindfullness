import asyncio
from google.genai import types
from google.adk.runners import InMemoryRunner
from google.adk.agents.llm_agent import LlmAgent

agent = LlmAgent(name="SimpleAgent", model="gemini-2.5-flash", instruction="Say hello!")
runner = InMemoryRunner(agent=agent, app_name="TestApp")

async def test():
    print(dir(runner.memory_service))
    try:
        await runner.memory_service.create_session(app_name="TestApp", user_id="demo", session_id="test_1")
        print("Created session!")
    except Exception as e:
        print("Create session failed:", e)

    msg = types.Content(role="user", parts=[types.Part.from_text(text="Hi")])
    for _ in runner.run(user_id="demo", session_id="test_1", new_message=msg): pass
    print("Runner success!")

asyncio.run(test())

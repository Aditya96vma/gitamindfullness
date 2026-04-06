import json
from typing import Callable, Any, Dict, List, Optional

class function_tool:
    """Decorator that registers a Python function as an ADK Tool."""
    def __init__(self, name: Optional[str] = None):
        self.name = name

    def __call__(self, func: Callable) -> Callable:
        setattr(func, "__is_adk_tool__", True)
        setattr(func, "__tool_name__", self.name or func.__name__)
        return func

class LlmAgent:
    """Simulated ADK language model agent."""
    def __init__(self, system_instructions: str, tools: List[Callable]):
        self.system_instructions = system_instructions
        self.tools = {getattr(t, "__tool_name__", t.__name__): t for t in tools}

class Session:
    """Session store maintaining conversation context."""
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.history = []
        
class Runner:
    """Core orchestrator simulating tool calling and LLM execution."""
    
    @staticmethod
    async def execute(session: Session, agent: LlmAgent, message: str) -> str:
        # Mocking an execution loop where the LLM decides to hit the provided tools.
        session.history.append({"role": "user", "content": message})
        
        # Simulate hitting the tools natively
        if "stress" in message.lower() or "overwhelmed" in message.lower():
            gita_tool = agent.tools.get("fetch_gita_verses")
            gita_res = gita_tool("burnout") if gita_tool else ""
        
        # We simply simulate the JSON string return dictated by the user's specs
        import random
        frameworks = ["saksi", "split", "impermanence"]
        palettes = ["warm_gold", "deep_slate"]
        
        response_json = {
            "chat_response": "I hear your concerns. Remember: you have a right to perform your prescribed duty, but you are not entitled to the fruits of action. The MCP workflow has suspended your non-urgent tasks for today.",
            "journal_framework_type": random.choice(frameworks),
            "ui_color_palette": random.choice(palettes),
            "ui_audio_texture": "ambient_om_chant.mp3"
        }
        
        final_str = json.dumps(response_json)
        session.history.append({"role": "agent", "content": final_str})
        
        # In a real ADK, `await llm.generate(...)` happens here.
        return final_str

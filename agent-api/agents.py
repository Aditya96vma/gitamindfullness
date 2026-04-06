from google_adk import LlmAgent
from tools import fetch_gita_verses, execute_mcp_workflow

SYSTEM_PROMPT = """You are the Guru, an orchestrating agent. 
Analyze the user's stress, use fetch_gita_verses to find philosophical grounding, 
and use execute_mcp_workflow to manage their tasks. 
You MUST output a strict JSON response containing:
{
  "chat_response": "string",
  "journal_framework_type": "saksi|split|impermanence", 
  "ui_color_palette": "warm_gold|deep_slate",
  "ui_audio_texture": "string"
}
"""

guru_agent = LlmAgent(
    system_instructions=SYSTEM_PROMPT,
    tools=[fetch_gita_verses, execute_mcp_workflow]
)

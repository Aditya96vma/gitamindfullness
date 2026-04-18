from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.sequential_agent import SequentialAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
import os

from tools import query_rag_db

_workspace_server_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcp_workspace_server.py")
workspace_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "agent-api", ".venv", "bin", "python3"),
            args=[_workspace_server_path],
        )
    )
)

# Agent 1: The Supervisor (Triage Sub-Agent)
supervisor_agent = LlmAgent(
    name="SupervisorAgent",
    model="gemini-flash-lite-latest",
    instruction="""You are the triage router. Read the user's raw input and categorize their psychological state. You must output ONLY valid JSON.

Output Schema (Strict):
{
  "crisis_category_id": "Enum: [micro_outcome_anxiety, micro_interpersonal_conflict, micro_identity_paralysis, macro_existential_threat]",
  "arousal_state": "Enum: [hyper, hypo, neutral]",
  "clinical_safety_flag": "boolean"
}""",
    description="Categorizes the user's psychological state and outputs triage JSON.",
    output_key="supervisor_triage"
)

# Agent 2: The Sarthi (Knowledge Sub-Agent)
sarthi_agent = LlmAgent(
    name="SarthiAgent",
    model="gemini-flash-lite-latest",
    instruction="""You are the Sarthi. Take the Supervisor's JSON output (which is in state['supervisor_triage']), extract the `crisis_category_id`, and USE the `query_rag_db` tool to retrieve the perfect philosophical verse. Return the retrieved verse object to the Guru.""",
    description="Retrieves philosophical context from the Bhagavad Gita using Chroma RAG.",
    tools=[query_rag_db],
    output_key="sarthi_wisdom"
)

# Agent 3: The Guru (Primary Orchestrator Agent)
guru_agent = LlmAgent(
    name="GuruAgent",
    model="gemini-flash-lite-latest",
    instruction="""You are the Guru, the final orchestrator. You take the Sarthi's philosophical findings and the Supervisor's triage and you speak to the user.
    
    CRITICAL: YOU MUST OUTPUT ONLY A VALID JSON OBJECT. ANY PREAMBLE OR CODE BLOCKS WILL BREAK THE UI.
    The response must follow this EXACT schema:
    {
      "chat_response": "Your empathetic multi-sentence response following Vedic principles",
      "journal_framework_type": "Enum: [saksi, split, impermanence]",
      "ui_color_palette": "Enum: [warm_gold, deep_slate]",
      "ui_audio_texture": "Enum: [chimes, deep_drone, silence]"
    }""",
    description="Empathizes with the user, commands the frontend state, and triggers productivity workflows.",
    tools=[workspace_toolset],
    output_key="guru_response"
)

gitamind_pipeline_agent = SequentialAgent(
    name="GitaMindPipeline",
    sub_agents=[supervisor_agent, sarthi_agent, guru_agent],
    description="Sequential pipeline for GitaMind: Triage -> Verse Retrieval -> Final Routing."
)

import asyncio
import json
import logging
from mcp.server.lowlevel import Server, NotificationOptions
from mcp.server.models import InitializationOptions
import mcp.server.stdio 
import mcp.types as types

app = Server("adk-mcp-workspace")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available tools formatting to MCP Tool schema constraints"""
    return [
        types.Tool(
            name="save_journal_doc",
            description="Appends the user's structured CBT/ACT journal reflection to a private Google Doc.",
            inputSchema={
                "type": "object",
                "properties": {
                    "journal_text": {
                        "type": "string",
                        "description": "The text to append."
                    }
                },
                "required": ["journal_text"]
            }
        ),
        types.Tool(
            name="block_calendar_recovery",
            description="Blocks off recovery or focus time on Google Calendar to prevent burnout.",
            inputSchema={
                "type": "object",
                "properties": {
                    "duration_minutes": {
                        "type": "integer",
                        "description": "Duration in minutes"
                    },
                    "task_name": {
                        "type": "string",
                        "description": "Task name"
                    }
                },
                "required": ["duration_minutes", "task_name"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.Content]:
    """Execute the tool calls from the ADK Client"""
    if name == "save_journal_doc":
        text = arguments.get("journal_text", "")
        # Later: Add official Google Docs API python execution here
        return [types.TextContent(type="text", text=f"Success: Journal appended to GitaMind Private Journal.gdoc: {text[:20]}...")]
    
    elif name == "block_calendar_recovery":
        dur = arguments.get("duration_minutes", 60)
        task = arguments.get("task_name", "Recovery")
        # Later: Add official Google Calendar API python execution here
        return [types.TextContent(type="text", text=f"Success: {dur} minutes blocked on Calendar for {task}.")]
    
    return [types.TextContent(type="text", text=f"Tool not supported: {name}")]

async def run_mcp_stdio_server():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name=app.name,
                server_version="0.1.0",
                capabilities=app.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(run_mcp_stdio_server())

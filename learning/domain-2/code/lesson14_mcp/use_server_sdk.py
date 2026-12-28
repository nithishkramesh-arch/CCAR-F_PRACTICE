"""
Lesson 14 (full file, part B): an agent that uses the MCP server from support_server.py

What it shows
  - An EXTERNAL MCP server (its own process) is given to the Agent SDK as a command to run.
    The key "support" in mcp_servers makes its tools appear as mcp__support__<tool>.
  - allowed_tools pre-approves the server's tools; "mcp__support__*" covers all of them.
  Compare Lesson 8: there the tools were IN-PROCESS (create_sdk_mcp_server). Here the
  same idea is a separate server, which any MCP client (Claude Code, Claude Desktop) can use.

Run (from this folder; needs: pip install claude-agent-sdk "mcp>=2")
  python use_server_sdk.py

Expected output (wording will vary)
  [tool] mcp__support__lookup_order {'order_id': '77120'}
  ===== RESULT =====
  Order 77120 is in transit and expected on 20 December 2026.

Cost: under a cent.
"""

import asyncio
import pathlib
import sys

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    ToolUseBlock,
    query,
)

HERE = pathlib.Path(__file__).parent

# ---- NEW IN THIS LESSON: connect an external MCP server by command ------------------
options = ClaudeAgentOptions(
    model="claude-haiku-5-5",
    mcp_servers={
        "support": {                                   # key -> tool names mcp__support__*
            "command": sys.executable,                 # the same Python running this file
            "args": [str(HERE / "support_server.py")],
        }
    },
    allowed_tools=["mcp__support__*"],                 # pre-approve every tool on this server
    tools=[],                                          # no built-in tools, so it can't Grep instead
    max_turns=5,
)
# ---- END NEW ---------------------------------------------------------------------


async def main() -> None:
    async for message in query(prompt="Where is order 77120?", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, ToolUseBlock):
                    print(f"[tool] {block.name} {block.input}")
        elif isinstance(message, ResultMessage):
            print("===== RESULT =====")
            print(message.result)


if __name__ == "__main__":
    asyncio.run(main())

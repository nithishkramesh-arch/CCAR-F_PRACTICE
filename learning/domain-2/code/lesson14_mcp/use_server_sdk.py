"""
Lesson 14 (full file, part B): an agent that uses the MCP server from support_server.py

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  In Lesson 8 the tools lived inside your own program, like a cook in your kitchen.
  Here the tools live in a separate shop (support_server.py). You tell the agent
  the shop's address, and it goes there whenever it needs an order looked up.

The file in 3 parts
  1. options.mcp_servers: {"support": {command to start support_server.py}}.
     The key "support" becomes the prefix, so the tool appears as
     mcp__support__lookup_order.
  2. options.allowed_tools = ["mcp__support__*"]: pre-approves every tool from that
     server, so the agent doesn't stop to ask permission.
  3. main(): runs query() with a question and prints each tool call and the result.

What happens when it runs
  The SDK starts the server process, Claude calls mcp__support__lookup_order with
  77120, the server answers, and Claude writes the reply.

Remember for the exam
  - MCP tool names follow mcp__<server key>__<tool>.
  - allowed_tools pre-approves; it doesn't add or remove tools.
  - The same server works in Claude Code via .mcp.json (project scope, shared
    with the team) or `claude mcp add` (local scope by default, just you).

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

"""
Lesson 14 (full file, part A): a small custom MCP server with a tool and a resource

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  An MCP server is a shop with two things on offer:
    a TOOL is a counter where you ask for one specific thing ("order 77120?"),
    a RESOURCE is the catalogue on the wall you can read before asking anything.
  Any MCP client (Claude Code, the Agent SDK, Claude Desktop) can walk in.

The file in 3 parts
  1. mcp = MCPServer("support"): creates the server. (MCP Python SDK version 2;
     version 1 called this FastMCP.)
  2. @mcp.tool() lookup_order: finds one order. Its docstring becomes the tool
     description Claude reads. A missing order returns a CallToolResult with
     is_error=True (the flag) and the structured details as text (the content),
     the same pattern as Lesson 12.
  3. @mcp.resource("catalog://refund-policies"): lists every refund policy, so
     Claude knows what exists without making exploratory tool calls.
  mcp.run() at the bottom starts it and waits for a client over stdio.

What happens when it runs
  Nothing visible: it waits for a client. Claude Code starts it through .mcp.json,
  or use_server_sdk.py starts it as a separate process.

Remember for the exam
  - Tools act on one item; resources expose catalogues upfront.
  - The failure flag is isError on the RESULT. Putting "isError" inside your normal
    JSON leaves it as text in a successful result.

Run
  You don't run this file by hand. Claude Code (via .mcp.json in this folder) or the
  agent in use_server_sdk.py starts it and talks to it over stdio.
  To check it starts:  python support_server.py   (it then waits silently; Ctrl+C to stop)
"""

import json

from mcp.server.mcpserver import MCPServer
from mcp.types import CallToolResult, TextContent

mcp = MCPServer("support")
ORDERS = {"77120": {"status": "in transit", "expected": "2026-12-20"}}


# ---- NEW IN THIS LESSON: one tool and one resource ---------------------------------
@mcp.tool()
def lookup_order(order_id: str) -> CallToolResult:
    """Looks up ONE order by its 5-digit number, e.g. 77120.
    Returns status and expected delivery date."""
    order = ORDERS.get(order_id)
    if order is None:
        # Lesson 12's MCP isError pattern: the FLAG on the result, the DETAILS in the content
        details = {"errorCategory": "validation", "isRetryable": False,   # same input fails again
                   "message": "No order with that number. Check the 5 digits with the customer."}
        return CallToolResult(content=[TextContent(type="text", text=json.dumps(details))],
                              is_error=True)
    return CallToolResult(content=[TextContent(type="text", text=json.dumps(order))])


@mcp.resource("catalog://refund-policies")
def refund_policies() -> str:
    """Every refund policy, so the agent knows what exists without searching."""
    return "30-day refunds; damaged items replaced; refunds over $500 need a human"
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    mcp.run()   # stdio by default: the client starts this process and talks over stdin/stdout

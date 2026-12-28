"""
Lesson 14 (full file, part A): a small custom MCP server with a tool and a resource

What it shows
  - A TOOL does something for one item: lookup_order. A missing order comes back
    as a failed result (isError: true) with structured details, as in Lesson 12.
  - A RESOURCE is a catalogue Claude can read upfront: catalog://refund-policies,
    so it doesn't make exploratory tool calls just to learn what policies exist.

  This uses the official MCP Python SDK, version 2 (pip install "mcp>=2").
  In version 2 the server class is MCPServer. Older tutorials use FastMCP, which was
  the version-1 name; `from mcp.server.fastmcp import FastMCP` fails on version 2.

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

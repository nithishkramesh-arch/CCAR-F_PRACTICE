# Lesson 14: MCP servers, complete example

| File | What it is |
|---|---|
| [.mcp.json](.mcp.json) | Project MCP config for Claude Code. Shared and safe to commit: it holds `${GITHUB_TOKEN}`, never the token itself. It registers GitHub's remote MCP server (over HTTP, with your token in a header) and your own `support` server. |
| [support_server.py](support_server.py) | Your custom MCP server: one tool (`lookup_order`) and one resource (`catalog://refund-policies`). |
| [use_server_sdk.py](use_server_sdk.py) | An Agent SDK program that starts `support_server.py` and lets Claude use its tool. |

## Try it in your Codespace

```bash
pip install "mcp>=2" claude-agent-sdk
cd learning/domain-2/code/lesson14_mcp

# 1. Agent SDK: Claude calls your server's tool
python use_server_sdk.py

# 2. Claude Code: start it in this folder, approve the project servers when asked, then
claude
#    type /mcp to see both servers, and ask: "Where is order 77120?"
```

The GitHub server needs `GITHUB_TOKEN` set, for example as a Codespaces secret, the same way you set `ANTHROPIC_API_KEY`. Without it, that one server fails to start, and `support` still works.

**Version note:** this uses version 2 of the MCP Python SDK, where the server class is `MCPServer`. Version 1 called it `FastMCP`, and many tutorials still show that name, which fails to import on version 2.

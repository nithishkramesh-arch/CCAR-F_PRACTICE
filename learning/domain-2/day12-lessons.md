# Day 12 (Wed Jan 6): Lessons

Questions for today: [Day 12 questions](day12-questions.md)

**Contents**

- [Lesson 14: Connecting MCP servers to Claude Code and agents](#lesson-14-connecting-mcp-servers-to-claude-code-and-agents)

## Lesson 14: Connecting MCP servers to Claude Code and agents

*Exam task 2.4 · Domain 2*

### 1. The idea

MCP servers plug outside systems (GitHub, Jira, your database) into Claude: shared servers go in the project's `.mcp.json`, personal ones in your own `~/.claude.json`, secrets come from environment variables, and **resources** let Claude see what data exists without hunting for it.

### 2. The analogy

Power sockets in a shared office.

- **The office's sockets** (project `.mcp.json`) are installed for everyone. Anyone who joins the team gets them.
- **Your own extension cable under your desk** (user `~/.claude.json`) is just for you. Try out a new gadget without affecting colleagues.
- **The building's electricity meter number** (a token) isn't painted on the wall. It's kept in a locked cabinet (an environment variable) and looked up when needed.
- **The noticeboard at the entrance** (an MCP resource) lists every room and what's in it, so you don't open every door to find the printer.

### 3. The picture

Where each MCP server goes:

| Server | Who needs it | Put it in |
| --- | --- | --- |
| Team's GitHub and Jira servers | Whole team | Project `.mcp.json`, committed to Git |
| A server you're experimenting with | Only you | User `~/.claude.json` |

The three scopes in full, with the command that creates each:

| Scope | Command | Stored in | Applies to |
| --- | --- | --- | --- |
| **Local** (the default) | `claude mcp add <name> ...` | `~/.claude.json`, under this project | Only you, only this project |
| **Project** | `claude mcp add --scope project <name> ...` | `.mcp.json` in the repo | Everyone who clones it (Claude Code asks each person to approve these servers) |
| **User** | `claude mcp add --scope user <name> ...` | `~/.claude.json` | Only you, in every project |

If the same server name is defined in more than one scope, local wins over project, and project over user.

What happens at start-up:

1. Claude Code reads **all** configured servers, project and user.
2. It connects and discovers every tool from every server.
3. All those tools are available **at the same time** in the session.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **MCP server** | A program that offers tools (and resources) to Claude through the Model Context Protocol |
| **`.mcp.json`** | Project-level MCP config, in the repo, shared with the team |
| **`~/.claude.json`** | User-level config, on your machine only |
| **Environment variable expansion** | Writing `${GITHUB_TOKEN}` in config, so the real secret is read from the environment and never committed |
| **MCP tool** | An **action** Claude can take, like `create_issue` |
| **MCP resource** | **Content** Claude can read, like a list of all open issues or a database schema |
| **Community server** | A ready-made MCP server for a common system, like Jira or GitHub |

### 5. Tiny code

**Project `.mcp.json`, shared and safe to commit:**

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": { "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}" }
    }
  }
}
```

The file contains `${GITHUB_TOKEN}`, not the token itself. Each developer sets `GITHUB_TOKEN` in their own environment, such as a Codespaces secret, as you did for your API key.

**A small custom MCP server with a tool and a resource.** Install with `pip install "mcp>=2"`, and save as `exercise-1-support-agent/support_server.py`.

```python
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("support")

@mcp.tool()
def lookup_order(order_id: str) -> dict:
    """Looks up ONE order by its 5-digit number, e.g. 77120.
    Returns status and expected delivery date."""
    return {"status": "in transit", "expected": "2026-12-20"}

@mcp.resource("catalog://refund-policies")
def refund_policies() -> str:
    """Every refund policy, so the agent knows what exists without searching."""
    return "30-day refunds; damaged items replaced; refunds over $500 need a human"

if __name__ == "__main__":
    mcp.run()
```

**Tool vs resource:** `lookup_order` **does** something for one order. The `refund-policies` resource is a **catalogue** Claude can read upfront, saving it from making several exploratory tool calls just to learn what policies exist.

**Two judgment calls the exam likes:**

- **Use a community server for standard systems** (Jira, GitHub). Build a custom server only for your team's own workflows.
- **If Claude keeps using `Grep` instead of your better MCP tool**, improve the MCP tool's description so it clearly explains what it can do and what it returns.

**Full example folder:** [lesson14_mcp/](code/lesson14_mcp/) holds the .mcp.json, the custom server, and an Agent SDK program that uses it, with a README on how to try both.

### 6. Exam tips

- **Shared team tooling** → project `.mcp.json` (version-controlled). **Personal or experimental** → user `~/.claude.json`.
- Secrets: use `${VAR}` expansion in `.mcp.json`. Never commit tokens.
- Tools from **all** configured servers are discovered at connection time and available together.
- **Resources** expose catalogues (issue summaries, documentation trees, database schemas), so the agent doesn't waste calls exploring.
- Prefer existing community servers for standard integrations; custom servers for team-specific workflows.
- If built-in tools win over a more capable MCP tool, the MCP tool's description is too weak.

### Next

Now answer the [Lesson 14 questions](day12-questions.md#lesson-14-questions).

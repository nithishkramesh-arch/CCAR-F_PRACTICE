# Day 12 (Wed Jan 6): Questions

Answer in your own words in `notes/`, then check: [Day 12 answers](day12-answers.md). Don't open the answers until you've written yours.

## Lesson 14 questions

*Lesson 14: Connecting MCP servers to Claude Code and agents*

### Check yourself

In `notes/lesson14.md`, in your own words:

1. When does an MCP server go in `.mcp.json`, and when in `~/.claude.json`?
2. How do you give an MCP server a token without committing the token to Git?
3. What's the difference between an MCP tool and an MCP resource? Give one example of each.

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your team wants everyone to have the same GitHub MCP server in Claude Code, without anyone committing their personal access token. What's the right setup?

- **A.** Each developer adds the server to their own `~/.claude.json` with their token written in.
- **B.** Add the server to the project's `.mcp.json` with `"${GITHUB_TOKEN}"`, and each developer sets `GITHUB_TOKEN` in their environment.
- **C.** Commit `.mcp.json` with a shared team token written in it.
- **D.** Describe the server in `CLAUDE.md` so Claude can connect to it.

**Q2.** Your agent makes 6–8 exploratory tool calls at the start of every task just to discover which documentation pages exist. What's the most effective change?

- **A.** Raise the agent's iteration cap.
- **B.** Add a `list_everything` tool that returns all page contents at once.
- **C.** Expose the documentation tree as an MCP resource the agent can read upfront.
- **D.** Tell the agent in the prompt to explore less.

**Q3.** Your team needs Claude Code to work with Jira. Someone proposes writing a custom MCP server from scratch. What's the best advice?

- **A.** Use an existing community Jira MCP server, and keep custom servers for team-specific workflows.
- **B.** Write the custom server, because community servers can't be trusted.
- **C.** Skip MCP and paste Jira tickets into the chat.
- **D.** Give Claude Code your Jira password in `CLAUDE.md`.

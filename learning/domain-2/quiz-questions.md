# Domain 2 quiz: questions

Day 13 (Thu Jan 7). Eight exam-style questions across Lessons 11–15. Target: 7 of 8. Write your answer and why each other option is wrong, then check [the answers](quiz-answers.md).

**Q1.** Logs show your support agent calls `get_customer` when users say "check order #12345". Both tools have one-line descriptions and accept similar IDs. What's the most effective **first** step?

- **A.** Add a routing layer that detects order numbers and calls `lookup_order` directly.
- **B.** Merge the two tools into one `lookup_entity` tool.
- **C.** Expand both descriptions with input formats, example queries and when to use each instead of the other.
- **D.** Add 8 few-shot examples of correct routing to the system prompt.

**Q2.** A billing API sometimes times out. Your tool returns `{"error": "Operation failed"}` for both timeouts and invalid card numbers. What changes the agent's behaviour most usefully?

- **A.** Return the error category and an `isRetryable` flag, so the agent retries timeouts but asks the user to fix invalid card numbers.
- **B.** Retry every failure automatically three times inside the tool.
- **C.** Tell the agent to apologise whenever a tool fails.
- **D.** Return an empty success for timeouts so the conversation can continue.

**Q3.** A coordinator gives one agent 18 tools covering search, analysis, writing and publishing. Tool choices are often wrong. What's the best fix?

- **A.** Use a larger model so it can handle more tools.
- **B.** Split the work across specialised agents, each with only the 4–5 tools its role needs.
- **C.** Sort the tools alphabetically.
- **D.** Add a description of all 18 tools to the system prompt.

**Q4.** A developer wants to try an experimental MCP server without affecting teammates. Where should they configure it?

- **A.** In the project's `.mcp.json`.
- **B.** In the project's `CLAUDE.md`.
- **C.** In a `.claude/rules/` file.
- **D.** In their user-level `~/.claude.json`.

**Q5.** An agent searching a customer database gets zero matches for a misspelt email. The search tool returns this as an error, and the agent retries five times. What's wrong?

- **A.** A successful search with no matches is a valid empty result, not an error; it should return success with zero matches.
- **B.** The retry limit should be raised to ten.
- **C.** The tool should crash so the problem gets noticed.
- **D.** The agent needs a bigger model.

**Q6.** You need to extract structured data from a document whose type (invoice, receipt or contract) is unknown, and Claude must never reply in plain text. Which `tool_choice` should you use?

- **A.** `auto`
- **B.** Forced selection of the invoice tool
- **C.** `any`
- **D.** No `tool_choice`, with a prompt asking for JSON

**Q7.** Claude Code keeps using Grep to search your issue tracker's exported files instead of your team's MCP search tool, which returns richer, linked results. What should you do first?

- **A.** Disable Grep for the whole team.
- **B.** Improve the MCP tool's description to explain what it searches and what it returns that Grep can't.
- **C.** Delete the exported files.
- **D.** Move the MCP server to user scope.

**Q8.** A function is re-exported from a wrapper module under two new names. An agent searching for the original name finds only half the callers. What method finds them all?

- **A.** Glob for all Python files.
- **B.** Read every file in the repository.
- **C.** Grep for the original name with a larger context window.
- **D.** Read the wrapper to list every exported name, then Grep for each name.

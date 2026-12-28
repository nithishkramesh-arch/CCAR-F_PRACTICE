# Domain 2 revision notes: Tool Design & MCP Integration (18%)

A one-page summary of Lessons 11–15 for daily revision. Tick a line only when you can explain it without looking.

## Tool descriptions (2.1)
- [ ] Descriptions are the main way Claude chooses tools; minimal descriptions cause misrouting.
- [ ] A strong description: purpose, input format, example query, edge cases, and a boundary (when to use the other tool).
- [ ] Overlapping tools: rename and rewrite (`analyze_content` → `extract_web_results`).
- [ ] Do-everything tools: split into focused tools with clear input/output contracts.
- [ ] Keyword-sensitive system-prompt lines can override good descriptions; review them.

## Structured errors (2.2)
- [ ] Return `errorCategory` (transient, validation, business, permission), `isRetryable` and a readable message in the result's content, and set `isError: true` on the result itself (MCP; `is_error` in the plain API).
- [ ] Generic "Operation failed" blocks good recovery decisions.
- [ ] Business-rule refusals: `isRetryable: false` plus a customer-friendly explanation.
- [ ] Valid empty results are successes, not errors. Access failures are errors.
- [ ] Subagents retry transient failures locally; pass up only what they can't fix, with what was tried and partial results.

## Tool distribution and tool_choice (2.3)
- [ ] 4–5 tools per agent beats 18; tools outside an agent's role get misused.
- [ ] Give small scoped cross-role tools (`verify_fact`) for frequent needs; route complex cases via the coordinator.
- [ ] Replace generic tools with constrained ones (`fetch_url` → `load_document`).
- [ ] `auto` may return text; `any` must call some tool; forced must call that tool.
- [ ] Force a tool for the first step, then continue in follow-up turns.

## MCP configuration and resources (2.4)
- [ ] Team servers in project `.mcp.json`; personal or experimental in `~/.claude.json` (local scope by default for `claude mcp add`, or `--scope user` for all your projects).
- [ ] Secrets via `${VAR}` expansion, never committed.
- [ ] Tools from all configured servers are discovered at connection and available together.
- [ ] Resources expose catalogues (issues, docs, schemas) to save exploratory calls.
- [ ] Community servers for standard systems; custom servers for team workflows.
- [ ] If Grep beats your MCP tool, improve the MCP tool's description.

## Built-in tools (2.5)
- [ ] Grep = contents; Glob = file names and paths.
- [ ] Edit needs unique anchor text; fallback is Read + Write.
- [ ] Explore incrementally: Grep entry points, Read, follow imports.
- [ ] Wrappers: list every exported name, then Grep each.

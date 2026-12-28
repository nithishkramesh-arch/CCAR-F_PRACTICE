# Exercise 2: Claude Code set up for a team

Day 19 (Fri Jan 15). Do this in your `CCAR-F_PRACTICE` repo, using Claude Code in your codespace. It practises Lessons 14 and 16–21, and matches exam Scenarios 2, 4 and 5.

**Goal:** configure the repo so any teammate who clones it gets the same Claude Code behaviour, then prove each piece works.

## Steps

1. **Project CLAUDE.md (Lesson 16).** Create a short root `CLAUDE.md` with your coding standards and testing conventions. Use `@import` for one longer standards file in `docs/`. Run `/memory` and confirm it's loaded.
2. **Path-scoped rules (Lesson 18).** Add `.claude/rules/api.md` with `paths: ["exercise-*/**/*.py"]` and `.claude/rules/testing.md` with `paths: ["**/test_*.py"]`. Ask Claude to edit a test file and a non-test file, and check that each rule applies only where it should.
3. **A team slash command (Lesson 17).** Add `.claude/commands/review.md` with your review checklist and `$ARGUMENTS`. Run `/review exercise-1-support-agent/`.
4. **A forked, restricted skill (Lesson 17).** Add `.claude/skills/analyze-codebase/SKILL.md` with `context: fork`, `allowed-tools: Read, Grep, Glob` (the exam's "restricted"; in practice it pre-approves), `disallowed-tools: Write, Edit` (which actually blocks them) and an `argument-hint`. Run it, and confirm the main conversation receives only the summary.
5. **Enforced settings (Lesson 16).** In `.claude/settings.json`, deny reading `.env` files, and add a `PostToolUse` hook that runs your linter after edits. Ask Claude to read a `.env` file and confirm it's blocked.
6. **MCP servers (Lesson 14).** Add your `support_server.py` from Lesson 14 to the project `.mcp.json`. Add a second, experimental server to your user `~/.claude.json`. Confirm both servers' tools are available in the same session.
7. **Plan mode vs direct (Lesson 19).** Try three tasks: a one-line bug fix (direct), moving all API calls into one module (plan, then direct), and a feature with two possible designs (plan). Note where planning helped.
8. **CI dry run (Lesson 21).** Run a review non-interactively in the terminal:
   `claude -p "Review exercise-1-support-agent for bugs" --output-format json --max-turns 10`
   Check that the output is valid JSON.

## Done when

- [ ] A teammate cloning the repo would get the CLAUDE.md, rules, command, skill, settings and project MCP server.
- [ ] You can explain, for each file you created, why it lives where it does (project vs user, CLAUDE.md vs rule vs skill vs settings).
- [ ] You've drawn the folder layout from memory.

Commit and push everything except personal files. `~/.claude.json` and `~/.claude/` live outside the repo and stay personal.

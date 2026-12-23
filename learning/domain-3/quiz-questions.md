# Domain 3 quiz: questions

Day 19 (Fri Jan 15). Eight exam-style questions across Lessons 16–21. Target: 7 of 8. Write your answer and why each other option is wrong, then check [the answers](quiz-answers.md).

**Q1.** Your codebase has React components, API handlers and database models, each with different conventions. Test files sit next to their source files everywhere. What's the most maintainable way to make Claude Code apply the right conventions automatically?

- **A.** One long root CLAUDE.md with a section per area.
- **B.** A skill for each code type that developers invoke before editing.
- **C.** `.claude/rules/` files with `paths:` glob patterns for each area and for test files.
- **D.** A CLAUDE.md in every subfolder.

**Q2.** You're asked to split a monolith into microservices, involving dozens of files and decisions about service boundaries. How should you start?

- **A.** Plan mode, to explore dependencies and design the approach before changing anything.
- **B.** Direct execution, letting the boundaries emerge as you go.
- **C.** Direct execution with a very long prompt describing every service.
- **D.** Direct execution, switching to plan mode only if it gets complicated.

**Q3.** A rule says "after every edit, run the formatter". Claude sometimes forgets. Where should this live?

- **A.** In CLAUDE.md, in bold.
- **B.** In a Claude Code hook that runs the formatter after edit tools.
- **C.** In a slash command developers run manually.
- **D.** In REVIEW.md.

**Q4.** A CI review job should spend at most $3 and never loop endlessly. Which options do this?

- **A.** `--output-format json` and `--json-schema`.
- **B.** `--append-system-prompt` with "be quick".
- **C.** A comment in CLAUDE.md asking for short runs.
- **D.** `--max-budget-usd 3` and `--max-turns`.

**Q5.** You want the CI reviewer to keep Claude Code's default behaviour but add your team's review focus. Which option fits?

- **A.** `--append-system-prompt`
- **B.** `--system-prompt`
- **C.** `-p` alone
- **D.** `--json-schema`

**Q6.** The same Claude Code session that generated a feature is then asked to review it, and misses subtle bugs. What's the better design?

- **A.** Ask the same session to "review very carefully".
- **B.** Enable extended thinking in the same session.
- **C.** Run the review in a separate, independent instance without the generator's reasoning.
- **D.** Review only the files with the most changes.

**Q7.** A developer runs a codebase-mapping skill that produces pages of output and crowds out the actual task. Which skill setting fixes this?

- **A.** `allowed-tools: Read`
- **B.** `argument-hint`
- **C.** `context: fork`
- **D.** Moving the skill to `~/.claude/skills/`

**Q8.** Claude Code keeps writing dates in a different format from the one you described in words. What's the most effective fix?

- **A.** Repeat the description.
- **B.** Give 2–3 concrete examples of inputs and the exact expected outputs.
- **C.** Switch to plan mode.
- **D.** Add the rule to REVIEW.md.

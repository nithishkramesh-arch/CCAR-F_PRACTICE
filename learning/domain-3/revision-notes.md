# Domain 3 revision notes: Claude Code Configuration & Workflows (20%)

A one-page summary of Lessons 16–21 for daily revision. Tick a line only when you can explain it without looking.

## CLAUDE.md hierarchy (3.1)
- [ ] User `~/.claude/CLAUDE.md` (only you), project `CLAUDE.md` or `.claude/CLAUDE.md` (team, via Git), directory `CLAUDE.md` (that folder).
- [ ] A teammate missing instructions → they're in someone's user-level file.
- [ ] `@import` keeps CLAUDE.md modular; packages import only their relevant standards.
- [ ] Big CLAUDE.md → split into `.claude/rules/` topic files.
- [ ] `/memory` shows which memory files are loaded.
- [ ] Preference → CLAUDE.md; prohibition → permission rules; must run every time → hook.

## Commands and skills (3.2)
- [ ] Team commands in `.claude/commands/`; personal in `~/.claude/commands/`.
- [ ] Skills: `.claude/skills/<name>/SKILL.md` with frontmatter.
- [ ] `context: fork` isolates verbose or exploratory output.
- [ ] `allowed-tools` = the exam's "restrict a skill's tools" (in practice it pre-approves them; `disallowed-tools` blocks). `argument-hint` shows the expected argument in autocomplete.
- [ ] Personal variant of a team skill → differently named copy in `~/.claude/skills/`.
- [ ] Skills = on demand; CLAUDE.md = always loaded.

## Path-scoped rules (3.3)
- [ ] `.claude/rules/` files with `paths:` globs load only for matching files.
- [ ] Better than directory CLAUDE.md for files spread across the codebase (tests).

## Plan mode vs direct (3.4)
- [ ] Plan: large, multi-file, architectural, several valid approaches. Direct: small, clear scope.
- [ ] Plan to investigate, then execute directly.
- [ ] Explore subagent isolates verbose discovery.

## Iterative refinement (3.5)
- [ ] 2–3 input/output examples beat prose.
- [ ] Test-driven: tests first, share failures.
- [ ] Interview pattern for unfamiliar domains.
- [ ] Interacting issues together; independent issues one at a time.

## CI/CD (3.6)
- [ ] `-p` for non-interactive runs.
- [ ] `--output-format json` + `--json-schema` for parseable findings.
- [ ] `--max-turns`, `--max-budget-usd` cap runs.
- [ ] `--system-prompt` replaces; `--append-system-prompt` extends.
- [ ] REVIEW.md = review-only instructions.
- [ ] Re-reviews include prior findings; test generation gets existing tests; independent reviewer instance.

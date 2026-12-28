# Lesson 16: a complete CLAUDE.md hierarchy

## How this works (plain language)

**The analogy.** Think of a company handbook. Head office writes the rules for everyone (the root `CLAUDE.md`). Each department adds a page with its own rules (`packages/billing/CLAUDE.md`), and only people in that department read it. Big handbooks get split into chapters (`.claude/rules/`). Some things aren't left to the handbook at all: the door is simply locked (`settings.json`).

**What each piece does:**
- **Root `CLAUDE.md`:** loads in every session in this project. It pulls in shared docs with `@docs/...` imports, so a guide is written once and reused.
- **`packages/*/CLAUDE.md`:** loads when Claude works on files in that folder, and imports only the docs that package needs. Billing gets money handling; web doesn't.
- **`.claude/rules/*.md`:** topic files. A rule without `paths:` loads every session, like part of the root file.
- **`.claude/settings.json`:** deny rules and a hook. These are *enforced* by Claude Code. Everything in the markdown files is an instruction Claude follows, not a lock.
- **Your own `~/.claude/CLAUDE.md`:** applies only to you and isn't in Git, so teammates never see it.

**Remember for the exam:** shared team rules go in the project files, which are committed. A new teammate missing a rule usually means it was in someone's personal file. Run `/memory` to see the memory files Claude Code knows about, and `/context all` to see what actually loaded.

A small project you can open in Claude Code to see who gets which instructions.

```text
lesson16_claude_md/
├── CLAUDE.md                     project instructions, imports two shared docs
├── docs/
│   ├── python-style.md           imported by the root and by packages/web
│   ├── testing-standards.md      imported by the root and by packages/billing
│   └── money-handling.md         imported ONLY by packages/billing
├── packages/
│   ├── billing/CLAUDE.md         chooses money-handling + testing standards
│   └── web/CLAUDE.md             chooses only the style guide
└── .claude/
    ├── rules/                    a big CLAUDE.md split into topic files
    │   ├── testing.md
    │   ├── api-conventions.md
    │   └── deployment.md
    └── settings.json             ENFORCED: deny rules + a hook (not just instructions)
```

## Try it (10 minutes)

```bash
cd learning/domain-3/code/lesson16_claude_md
claude
```

1. Run `/memory`. You should see the project `CLAUDE.md` and your own `~/.claude/CLAUDE.md` if you have one.
2. Ask: "Which instructions apply when you edit packages/billing/refunds.py?" Claude should mention the money rules. Ask the same about `packages/web/views.py`: no money rules there. A subfolder's CLAUDE.md loads when Claude works on files in that folder.
3. Ask Claude to read `.env`. The deny rule blocks it. That is the difference between an instruction ("please don't") and settings (Claude Code blocks it). For real isolation of secrets, also use sandboxing: a deny rule for the Read tool doesn't stop every possible route, such as a Bash command. To try it, first copy the sample: `cp .env.example .env`.

The `PostToolUse` hook runs `ruff check .` after every edit. Install ruff (`pip install ruff`) to see it, or remove the hook.

**"It works for me but not for my teammate":** the instruction is probably in your `~/.claude/CLAUDE.md`, which is never shared. Move it into this project's `CLAUDE.md` and commit it.

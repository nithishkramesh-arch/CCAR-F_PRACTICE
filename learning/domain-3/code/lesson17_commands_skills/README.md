# Lesson 17: a team slash command and a team skill

## How this works (plain language)

**The analogy.** A slash command is a recipe card you pull out on purpose: "/review, follow these steps". A skill is a specialist you can call by name, who works in a back room and only brings you the finished report. Claude can also call them in on its own when the task matches their description.

**What each piece does:**
- **`.claude/commands/review.md`:** a team command. Typing `/review sample_app/` puts the file's text into the prompt, with `$ARGUMENTS` replaced by `sample_app/`.
- **`.claude/skills/analyze-codebase/SKILL.md`:** a team skill. Its frontmatter controls how it runs:
  - `context: fork` runs it in a separate context, so only the summary comes back.
  - `allowed-tools` pre-approves tools; `disallowed-tools` blocks them.
  - `argument-hint` is only an autocomplete hint.
- **`sample_app/`:** a tiny app with a planted secret, so `/review` has something to find.

**Remember for the exam:** project commands and skills (`.claude/`) are shared through Git. Personal ones go in `~/.claude/`, under a different name. Use a skill with `context: fork` when the work is noisy and you only want the result.

```text
lesson17_commands_skills/
├── .claude/
│   ├── commands/review.md                 -> /review <path>
│   └── skills/analyze-codebase/SKILL.md   -> /analyze-codebase <folder>, or used by Claude on its own
└── sample_app/                            a tiny app to try them on (it has a planted secret)
```

Both live in `.claude/` and are committed to Git, so everyone on the team gets them.

## Try it (15 minutes)

```bash
cd learning/domain-3/code/lesson17_commands_skills
claude
```

- `/review sample_app/`: `$ARGUMENTS` becomes `sample_app/`. Expect a finding for the hard-coded `API_KEY` in `orders.py`, in the format file, line, issue, severity, fix.
- `/analyze-codebase sample_app`: runs in a forked context (`context: fork`), so the exploring stays out of your conversation and you only get the summary. Read, Grep and Glob run without permission prompts (`allowed-tools`); Write and Edit are blocked (`disallowed-tools`). Bash is left available because on Linux Claude searches with Bash `grep` and `find`; under normal permissions it still asks before running anything else.
- Type `/analyze-codebase` and look at the autocomplete: the `argument-hint` shows what to pass.

**Your personal variant:** copy the skill to `~/.claude/skills/analyze-codebase-detailed/`, rename it in the frontmatter, and change your copy. Never edit the team one for personal taste, because that changes it for everyone.

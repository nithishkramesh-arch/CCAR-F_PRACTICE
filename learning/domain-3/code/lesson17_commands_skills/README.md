# Lesson 17: a team slash command and a team skill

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
- `/analyze-codebase sample_app`: runs in a forked context (`context: fork`), so the exploring stays out of your conversation and you only get the summary. It can only Read, Grep and Glob.
- `/analyze-codebase` with no folder: the `argument-hint` tells you what to pass.

**Your personal variant:** copy the skill to `~/.claude/skills/analyze-codebase-detailed/`, rename it in the frontmatter, and change your copy. Never edit the team one for personal taste, because that changes it for everyone.

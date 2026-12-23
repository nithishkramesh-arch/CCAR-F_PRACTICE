# Day 15 (Mon Jan 11): Questions

Answer in your own words in `notes/`, then check: [Day 15 answers](day15-answers.md). Don't open the answers until you've written yours.

## Lesson 17 questions

*Lesson 17: Slash commands and skills*

### Check yourself

In `notes/lesson17.md`, in your own words:

1. Where does a slash command go so every teammate gets it? Where for only you?
2. What do `context: fork`, `allowed-tools` and `argument-hint` each do?
3. When is something a skill, and when should it be in CLAUDE.md?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** You want a `/review` command that every developer gets when they clone the repository. Where should you create it?

- **A.** In `~/.claude/commands/` on each developer's machine.
- **B.** In the project `CLAUDE.md`.
- **C.** In a `.claude/config.json` file with a commands list.
- **D.** In `.claude/commands/` in the repository.

**Q2.** A codebase-analysis skill prints hundreds of lines of exploration, and afterwards the main conversation is cluttered and Claude loses track of the original task. What should you add to the skill?

- **A.** `context: fork` in its frontmatter.
- **B.** A request to "be brief" in the skill text.
- **C.** `allowed-tools: Write`.
- **D.** A higher `max_tokens`.

**Q3.** You want a more detailed version of the team's `analyze-codebase` skill, just for yourself. What should you do?

- **A.** Edit `.claude/skills/analyze-codebase/SKILL.md` and push it.
- **B.** Create a personal skill with a different name in `~/.claude/skills/`.
- **C.** Add your changes to the project CLAUDE.md.
- **D.** Ask teammates to stop using the original skill.

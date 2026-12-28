# Day 15 (Mon Jan 11): Lessons

Questions for today: [Day 15 questions](day15-questions.md)

**Contents**

- [Lesson 17: Slash commands and skills](#lesson-17-slash-commands-and-skills)

## Lesson 17: Slash commands and skills

*Exam task 3.2 · Domain 3*

### 1. The idea

Slash commands and skills are reusable workflows you invoke on demand: put them in the project's `.claude/` folder to share with the team, or in your home folder to keep them personal, and use skill settings to isolate their output and limit their tools.

### 2. The analogy

A kitchen.

- **CLAUDE.md** is the kitchen rules on the wall: "wash your hands", "label everything". Always in force.
- **A slash command or skill** is a recipe card you pull out **when you need that dish**, e.g. "make the team's standard review".
- **The team recipe box** (`.claude/commands/`, `.claude/skills/`) is shared with every cook. **Your own recipe notebook** (`~/.claude/...`) is just for you.
- **`context: fork`** is cooking a messy dish in a **separate prep kitchen**, so the main kitchen stays clean. Only the finished dish comes back.
- **`allowed-tools`** is saying "for this recipe, the knife and the board are ready to use without asking". (To *forbid* a tool there is a separate list; see the box in section 5.)

### 3. The picture

| Need | Use | Where |
| --- | --- | --- |
| A rule that always applies | CLAUDE.md | Project root |
| A team workflow run on demand | Slash command or skill | `.claude/commands/` or `.claude/skills/` (shared via Git) |
| Your own personal workflow | Slash command or skill | `~/.claude/commands/` or `~/.claude/skills/` |
| Your own variant of a team skill | Personal skill with a **different name** | `~/.claude/skills/` |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Slash command** | A markdown file you run by typing `/name` in Claude Code |
| **Skill** | A folder with a `SKILL.md` file describing a task-specific workflow |
| **Frontmatter** | Settings at the top of a file between `---` lines |
| **`context: fork`** | Runs the skill in an isolated sub-agent, so its long output doesn't fill the main conversation |
| **`allowed-tools`** | Tools the skill may use **without asking for permission** while it runs. The exam guide calls this "restricting tool access" |
| **`argument-hint`** | Shown in the `/` autocomplete so the developer knows what argument to give, e.g. `[folder to analyse]` |
| **`$ARGUMENTS`** | Placeholder in a command for whatever the user typed after the command name |

### 5. Tiny code

**A team slash command:** `.claude/commands/review.md`, committed to Git, so everyone gets `/review`.

```markdown
Review the changes in $ARGUMENTS against our checklist:
1. Bugs and edge cases
2. Security: secrets, injection, unsafe input
3. Missing tests
Report each finding as: file, line, issue, severity, suggested fix.
Skip style nitpicks.
```

**A team skill with frontmatter:** `.claude/skills/analyze-codebase/SKILL.md`

```markdown
---
name: analyze-codebase
description: Maps an unfamiliar folder and summarises its structure and entry points.
context: fork
allowed-tools: Read, Grep, Glob
argument-hint: "[folder to analyse]"
---
Explore the folder given. List the entry points, the main modules and how they
connect. Return a summary of at most 20 lines.
```

Why each setting:

- **`context: fork`:** exploring a folder produces a lot of verbose output. Forking keeps it out of your main conversation; you only get the 20-line summary.
- **`allowed-tools: Read, Grep, Glob`:** analysis only needs to read, so these run without permission prompts.
- **`argument-hint`:** when someone types `/analyze-codebase`, the autocomplete shows `[folder to analyse]`, so they know to pass a folder.

> **Exam wording vs current Claude Code.** The exam guide says `allowed-tools` *restricts* a skill's tools, so that is the exam answer. In current Claude Code it **pre-approves** the listed tools: other tools can still be called under your normal permission settings. To actually **block** tools while a skill runs, list them in `disallowed-tools` (for example `disallowed-tools: Write, Edit`), or use permission deny rules (Lesson 16). Also: on Linux, macOS and WSL, Grep and Glob are not available by default, and Claude searches with Bash instead.

**Your personal variant:** don't edit the team skill (that changes it for everyone). Copy it to `~/.claude/skills/analyze-codebase-detailed/` under a **different name** and change your copy.

**Try it (15 minutes):** create `.claude/commands/review.md` in your repo, start `claude` and run `/review exercise-1-support-agent/`.

**Full example folder:** [lesson17_commands_skills/](code/lesson17_commands_skills/) the /review command and the analyze-codebase skill in their real locations, with a tiny app to try them on.

### 6. Exam tips

- **Project commands** in `.claude/commands/` are shared through version control. **Personal** ones go in `~/.claude/commands/`.
- Skills live in `.claude/skills/` with a `SKILL.md`. Frontmatter: `context: fork`, `allowed-tools`, `argument-hint`.
- `context: fork` isolates verbose or exploratory output from the main session.
- `allowed-tools` is the exam's answer for "restrict a skill's tools", e.g. read-only analysis. (In practice it pre-approves; `disallowed-tools` blocks.)
- Personal changes to a team skill: make a **differently named** copy in `~/.claude/skills/`.
- **Skills** = on-demand, task-specific. **CLAUDE.md** = always loaded, universal standards.

### Next

Now answer the [Lesson 17 questions](day15-questions.md#lesson-17-questions).

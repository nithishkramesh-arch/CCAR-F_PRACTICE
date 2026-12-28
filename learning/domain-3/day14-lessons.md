# Day 14 (Fri Jan 8): Lessons

Questions for today: [Day 14 questions](day14-questions.md)

**Contents**

- [Lesson 16: CLAUDE.md: who gets which instructions](#lesson-16-claudemd-who-gets-which-instructions)

## Lesson 16: CLAUDE.md: who gets which instructions

*Exam task 3.1 · Domain 3 (20% of the exam)*

### 1. The idea

`CLAUDE.md` files give Claude Code standing instructions, and **where** a file lives decides who gets it: your home folder is only for you, the project is for the whole team, and a subfolder applies only there.

### 2. The analogy

Rules in a company.

- **Your personal notebook** (user-level) has your own habits. Colleagues never see it.
- **The company handbook** (project-level), handed to every new joiner, is where team rules belong.
- **A sign on the lab door** (directory-level) has extra rules for one room only.
- **The handbook can say "see the Safety Manual, chapter 3"** (`@import`) instead of copying the whole chapter in.

A classic mistake: a team rule written only in your personal notebook. You follow it; the new joiner never hears of it.

### 3. The picture

The three levels and when each one loads:

```mermaid
flowchart TB
    U["User level<br/>~/.claude/CLAUDE.md<br/>only you"] --> S["What Claude Code<br/>follows in this session"]
    P["Project level<br/>CLAUDE.md or .claude/CLAUDE.md<br/>whole team, via Git"] --> S
    D["Directory level<br/>src/api/CLAUDE.md<br/>only for that folder"] --> S
```

- **User and project** files load when the session starts.
- A **directory-level** file loads only once Claude reads or edits a file in that folder. That's why per-package files keep unrelated rules out of other sessions, and why `/context all` won't show a package's file until it loads (watch for the `Loaded` line when it does).
- **`@imports`** load together with the file that imports them. They organise a long file but don't save context; directory-level files and path-scoped rules (Lesson 18) do.

**Preference, prohibition, or must-run? Choose the right mechanism:**

| The requirement is... | Example | Put it in |
| --- | --- | --- |
| A **preference** or convention | "Use async/await in API handlers" | `CLAUDE.md` |
| A **prohibition** | "Never read `.env` files" | Permission rules in settings (`deny`) |
| An **action that must run every time** | "Run the linter after every edit" | A Claude Code **hook** |

`CLAUDE.md` is guidance Claude usually follows. Permissions and hooks are **enforced**, the same idea as Lesson 6: guarantees need configuration or code, not words.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **CLAUDE.md** | A markdown file of instructions Claude Code loads automatically |
| **User level** | `~/.claude/CLAUDE.md`: applies to you in every project, never shared |
| **Project level** | `CLAUDE.md` at the repo root (or `.claude/CLAUDE.md`): committed and shared with the team |
| **Directory level** | A `CLAUDE.md` inside a subfolder: extra instructions for that folder |
| **@import** | A line like `@docs/api-standards.md` that pulls another file into CLAUDE.md |
| **`.claude/rules/`** | A folder of small topic files (`testing.md`, `deployment.md`) instead of one giant CLAUDE.md |
| **/memory** | A Claude Code command that shows which memory files are loaded |
| **Permission rules** | `allow` / `deny` lists in `.claude/settings.json` that Claude Code enforces |

### 5. Tiny code

**Project `CLAUDE.md`, short, with imports.** Save at your repo root.

```markdown
# Project instructions

- Python 3.12. Use type hints on every function.
- Tests live in tests/ and use pytest.
- Never print API keys or tokens.

@docs/python-style.md
@docs/testing-standards.md
```

**A package that only needs some standards:**

```markdown
# packages/billing/CLAUDE.md
@../../docs/money-handling.md
@../../docs/testing-standards.md
```

The billing package's maintainers choose which standards apply to it. Other packages import different ones.

**Splitting a huge CLAUDE.md into topic files:**

```text
.claude/rules/
├── testing.md
├── api-conventions.md
└── deployment.md
```

**Enforced configuration in `.claude/settings.json`:**

```json
{
  "permissions": {
    "deny": ["Read(./.env)", "Bash(rm -rf:*)"]
  },
  "hooks": {
    "PostToolUse": [
      { "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "ruff check ." }] }
    ]
  }
}
```

**Try it in Claude Code (10 minutes):** create the project `CLAUDE.md` above in your repo, start `claude`, and run `/memory`. Check that your project file is listed. Then ask Claude to write a function, and see whether it follows your rules.

**Diagnosing "it works for me but not for my teammate":** the instruction is probably in **your** `~/.claude/CLAUDE.md`. Move it to the project `CLAUDE.md` and commit it. `/memory` on each machine shows which files are loaded.

**Full example folder:** [lesson16_claude_md/](code/lesson16_claude_md/) a small project with every file above in place (root and package CLAUDE.md files, imported docs, split rules, settings.json), plus steps to check them in Claude Code.

### 6. Exam tips

- User-level `~/.claude/CLAUDE.md` is **not** shared through Git. Team instructions belong at project level.
- A new team member missing instructions → they're in someone's user-level file. Move them to the project.
- Use `@import` to keep CLAUDE.md modular and to include only the standards each package needs.
- Split a big CLAUDE.md into topic files in `.claude/rules/`.
- `/memory` shows which memory files are loaded: the first step when behaviour differs between sessions or people.
- Preference → CLAUDE.md. Prohibition → permission rules. Must run every time → hook.

### Next

Now answer the [Lesson 16 questions](day14-questions.md#lesson-16-questions).

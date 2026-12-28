# Day 16 (Tue Jan 12): Lessons

Questions for today: [Day 16 questions](day16-questions.md)

**Contents**

- [Lesson 18: Rules that load only for matching files](#lesson-18-rules-that-load-only-for-matching-files)
- [Lesson 19: Plan mode vs direct execution](#lesson-19-plan-mode-vs-direct-execution)

## Lesson 18: Rules that load only for matching files

*Exam task 3.3 · Domain 3*

### 1. The idea

A rule file in `.claude/rules/` can say which files it applies to, using glob patterns, so Claude Code loads that rule only when it's working on matching files, wherever they live in the codebase.

### 2. The analogy

A hospital with a rule: "anyone handling **X-ray films** must wear a lead apron". X-ray films are in many rooms, not one department. A sign on one door (a directory-level CLAUDE.md) would miss them in the other rooms. Instead, the rule is attached to **the films themselves**: wherever you pick one up, the rule applies.

### 3. The picture

| Convention applies to... | Use |
| --- | --- |
| Files of one kind, **spread across many folders** (all `*.test.tsx`, all Terraform files) | `.claude/rules/` file with a `paths:` glob |
| Everything inside **one folder** | A `CLAUDE.md` in that folder works too |
| The whole project | Project `CLAUDE.md` |

Path-scoped rules load **only** when Claude works with matching files (reads or edits them; the exam guide says "when editing"), so they don't waste context on unrelated work.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Path-scoped rule** | A rule file that applies only to files matching its patterns |
| **`paths:` frontmatter** | The list of glob patterns at the top of a rule file |
| **Conditional loading** | The rule is loaded only when it's relevant |

### 5. Tiny code

**`.claude/rules/testing.md`:** applies to every test file, wherever it is.

```markdown
---
paths: ["**/*.test.tsx", "**/test_*.py"]
---
- Use the Arrange / Act / Assert layout.
- One behaviour per test; name tests after the behaviour.
- Use the shared fixtures in tests/fixtures/, never real customer data.
```

**`.claude/rules/terraform.md`:** applies only under the terraform folder.

```markdown
---
paths: ["terraform/**/*"]
---
- Every resource has owner and cost-centre tags.
- Never hard-code credentials; use variables.
```

**Try it:** create `.claude/rules/testing.md` with `paths: ["**/test_*.py"]`, then ask Claude Code to write a test for your Lesson 3 agent. Check that it follows the rule. Then ask it to edit a non-test file, and notice that the rule isn't used.

**Full example folder:** [lesson18_path_rules/](code/lesson18_path_rules/) both rules plus a test file, a Terraform file and an ordinary file, so you can see which rule loads for which file.

### 6. Exam tips

- `.claude/rules/` files with YAML `paths:` globs load only when editing matching files: less irrelevant context, fewer tokens.
- Glob rules beat directory `CLAUDE.md` files for conventions spread across the codebase (test files next to the code they test).
- The exam's sample question 6 is exactly this: test files spread throughout → path-scoped rules, not per-directory CLAUDE.md, not skills, not one giant root file.

## Lesson 19: Plan mode vs direct execution

*Exam task 3.4 · Domain 3*

### 1. The idea

Use **plan mode** when a task is big, touches many files or has several valid approaches, so Claude explores and designs before changing anything; use **direct execution** for small, clear changes.

### 2. The analogy

Home repairs. Replacing a light bulb? Just do it. Knocking down a wall to make an open kitchen? First check which walls carry the house, where the pipes run, and agree a plan, because a mistake halfway through is very expensive to undo.

### 3. The picture

| Task | Mode | Why |
| --- | --- | --- |
| Fix a bug in one function with a clear stack trace | **Direct** | Small, clear scope |
| Add a date check to one form field | **Direct** | One file, one obvious change |
| Migrate a library used in 45+ files | **Plan**, then direct | Many files, order matters |
| Split a monolith into microservices | **Plan** | Architectural decisions, many valid approaches |
| Choose between two integrations with different infrastructure needs | **Plan** | A design decision comes first |

The common winning pattern: **plan mode to investigate and design, then direct execution to carry out the agreed plan.**

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Plan mode** | Claude Code explores and proposes a plan without editing files (Shift+Tab to switch modes) |
| **Direct execution** | Claude Code makes the changes straight away |
| **Explore subagent** | A built-in helper that does verbose discovery and returns only a summary, keeping the main context clean |
| **Rework** | Redoing work because the first attempt went the wrong way |

### 5. Tiny code

These are Claude Code habits rather than Python code. Try them in your codespace:

```text
# 1. Switch to plan mode: press Shift+Tab until the mode line shows plan mode.
# 2. Ask a big question:
Plan how to move all API calls in exercise-1-support-agent into one
client module. Don't change files yet; list the files affected and the steps.
# 3. Read the plan and ask for changes until you're happy with it.
# 4. Approve the plan when Claude Code asks (you choose how edits are approved),
#    and Claude then carries it out.
```

**Explore subagent:** for a long discovery phase (e.g. "find every place we call the payments API"), let Claude delegate the searching to the Explore subagent. Your main conversation receives a short summary instead of hundreds of lines of search results, so it doesn't run out of context before the real work starts.

### 6. Exam tips

- **Plan mode:** large-scale changes, multiple valid approaches, architectural decisions, multi-file changes.
- **Direct execution:** simple, well-scoped changes (single-file bug fix, one validation check).
- Plan mode allows safe exploration and design before committing to changes, preventing costly rework.
- Combine them: plan to investigate, then execute directly.
- The Explore subagent isolates verbose discovery output, preventing context exhaustion.
- When the question already states the complexity ("dozens of files", "service boundaries"), don't pick "start direct and switch if needed".

### Next

Now answer the [Day 16 questions](day16-questions.md).

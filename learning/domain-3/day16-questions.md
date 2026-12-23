# Day 16 (Tue Jan 12): Questions

Answer in your own words in `notes/`, then check: [Day 16 answers](day16-answers.md). Don't open the answers until you've written yours.

## Lesson 18 questions

*Lesson 18: Rules that load only for matching files*

### Check yourself

In `notes/lesson18.md`, in your own words:

1. What does the `paths:` frontmatter in a rule file do?
2. Why is a path-scoped rule better than a directory CLAUDE.md for test files?

### Practice questions

**Q1.** Test files sit next to the code they test, in dozens of folders. You want every test to follow the same conventions automatically. What's the most maintainable setup?

- **A.** A `CLAUDE.md` in every folder that contains tests.
- **B.** A `.claude/rules/testing.md` with `paths: ["**/*.test.tsx"]`.
- **C.** A `/testing` skill that developers run before writing tests.
- **D.** One long section about tests in the root CLAUDE.md, trusting Claude to apply it.

## Lesson 19 questions

*Lesson 19: Plan mode vs direct execution*

### Check yourself

In `notes/lesson19.md`, in your own words:

1. Give two tasks that need plan mode and two that suit direct execution.
2. What does the Explore subagent protect you from?

### Practice questions

**Q1.** You must migrate a logging library used in 52 files, and the new library handles errors differently. What's the best approach?

- **A.** Direct execution, file by file, fixing problems as they appear.
- **B.** Direct execution with one very detailed prompt.
- **C.** Plan mode to map usages and design the migration, then direct execution to apply it.
- **D.** Start direct and switch to plan mode only if something breaks.

**Q2.** A single-file bug has a clear stack trace pointing at a missing null check. Which mode fits?

- **A.** Direct execution.
- **B.** Plan mode, with a full design review.
- **C.** Plan mode with the Explore subagent.
- **D.** Neither: rewrite the module.

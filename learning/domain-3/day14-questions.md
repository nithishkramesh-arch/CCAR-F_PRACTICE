# Day 14 (Fri Jan 8): Questions

Answer in your own words in `notes/`, then check: [Day 14 answers](day14-answers.md). Don't open the answers until you've written yours.

## Lesson 16 questions

*Lesson 16: CLAUDE.md: who gets which instructions*

### Check yourself

In `notes/lesson16.md`, in your own words:

1. Name the three CLAUDE.md levels and who each one applies to.
2. A teammate says Claude ignores a team rule that works perfectly for you. What's the likely cause, and how do you check?
3. When do you use CLAUDE.md, a permission rule, or a hook?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A new developer joins and Claude Code doesn't follow the team's testing conventions for them, though it does for everyone else. What's the most likely cause?

- **A.** The new developer's model is different.
- **B.** The conventions are written in the other developers' user-level `~/.claude/CLAUDE.md`, not the project `CLAUDE.md`.
- **C.** The new developer hasn't run the tests yet.
- **D.** CLAUDE.md files only load after a week.

**Q2.** Security says Claude Code must never read `.env` files in this repository. Where should this go?

- **A.** A line in the project `CLAUDE.md`: "Don't read .env files."
- **B.** A comment at the top of each `.env` file.
- **C.** A deny rule in the project's Claude Code settings permissions.
- **D.** The user-level `CLAUDE.md` of each developer.

**Q3.** Your monorepo's root CLAUDE.md is 900 lines covering every package's standards. Claude often applies the wrong package's rules. What's the most maintainable fix?

- **A.** Keep a short root file, and have each package's CLAUDE.md `@import` only the standards files relevant to it.
- **B.** Make the root file even more detailed.
- **C.** Delete CLAUDE.md and repeat the rules in every prompt.
- **D.** Move everything to user-level files.

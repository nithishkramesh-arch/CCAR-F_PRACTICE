# Day 17 (Wed Jan 13): Questions

Answer in your own words in `notes/`, then check: [Day 17 answers](day17-answers.md). Don't open the answers until you've written yours.

## Lesson 20 questions

*Lesson 20: Getting better results step by step*

### Check yourself

In `notes/lesson20.md`, in your own words:

1. Why do input/output examples beat a long description?
2. Describe test-driven iteration in four steps.
3. When should you report all problems in one message, and when one at a time?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** You've described the date format you want three times in different words, and Claude Code still formats dates inconsistently. What's the most effective next step?

- **A.** Describe the format again in capital letters.
- **B.** Switch to a larger model.
- **C.** Ask Claude to be more careful.
- **D.** Give 2–3 concrete examples of input dates and the exact output you expect.

**Q2.** You're asking Claude Code to build a caching layer in a system you don't know well. What's the best way to start?

- **A.** Ask Claude to interview you first about invalidation, failure modes and sizes, then implement.
- **B.** Ask for the fastest possible implementation and fix problems later.
- **C.** Copy a cache from another project unchanged.
- **D.** Use direct execution with no further input.

**Q3.** A review finds two problems: the input validation rules are wrong, and the error messages don't match the validation results. Fixing one changes the other. How should you report them?

- **A.** One problem per message, validation first.
- **B.** Both together in one detailed message, explaining how they interact.
- **C.** Only the bigger problem; the other will fix itself.
- **D.** Rewrite the module from scratch.

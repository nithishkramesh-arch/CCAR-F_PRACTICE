# Day 6 (Tue Dec 29): Questions

Answer in your own words in `notes/`, then check: [Day 6 answers](day06-answers.md). Don't open the answers until you've written yours.

## Lesson 9 questions

*Lesson 9: Fixed steps vs adaptive steps*

### Check yourself

In `notes/lesson9.md`, in your own words:

1. Give one task from your own work that suits a fixed chain, and one that needs adaptive steps.
2. Why does a 14-file review in one pass give uneven results?
3. What does the integration pass catch that per-file passes miss?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A single-pass review of a 14-file pull request gives detailed comments on some files, misses obvious bugs in others, and contradicts itself across files. What should you change?

- **A.** Use a model with a larger context window.
- **B.** Require developers to split pull requests into 3–4 files.
- **C.** Run the review three times and report only issues found at least twice.
- **D.** Review each file in its own pass, then run one integration pass for cross-file issues.

**Q2.** You ask an agent to “improve test coverage across our 10-year-old billing system”. Which approach should it take?

- **A.** Generate tests for every file in alphabetical order, using one template.
- **B.** Put the whole codebase in one prompt and ask for all the tests at once.
- **C.** Map the codebase, find the high-risk untested areas, plan by priority, and adjust as dependencies appear.
- **D.** Ask the team to list every function needing tests before starting.

## Lesson 10 questions

*Lesson 10: Pausing, resuming and forking sessions*

### Check yourself

In `notes/lesson10.md`, in your own words:

1. You investigated a repo yesterday, and 30 files changed overnight. Resume or start fresh? Why?
2. Only 2 files changed. What do you tell the resumed session?
3. Why fork instead of trying both approaches one after another in the same session?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** You resume yesterday’s code investigation. A teammate has since refactored 3 of 200 files, and the agent now mentions functions that no longer exist. What’s the best next step?

- **A.** Start a new session and re-explore all 200 files from scratch.
- **B.** Tell the resumed session which 3 files changed and ask it to re-analyse them.
- **C.** Fork the session and continue in the fork.
- **D.** Keep going; the agent will notice the changes on its own.

**Q2.** After analysing a codebase, you want to compare two refactoring approaches fairly, without the first attempt influencing the second. What should you do?

- **A.** Fork the session twice from the analysis, and try one approach in each fork.
- **B.** Try approach 1, then approach 2, in the same session.
- **C.** Start two brand-new sessions with no analysis.
- **D.** Ask the agent to imagine both approaches in one reply.

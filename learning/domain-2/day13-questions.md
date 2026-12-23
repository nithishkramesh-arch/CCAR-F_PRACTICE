# Day 13 (Thu Jan 7): Questions

Answer in your own words in `notes/`, then check: [Day 13 answers](day13-answers.md). Don't open the answers until you've written yours.

## Lesson 15 questions

*Lesson 15: The built-in tools: Read, Write, Edit, Bash, Grep, Glob*

### Check yourself

In `notes/lesson15.md`, in your own words:

1. What's the difference between Grep and Glob? Give one example of each.
2. Edit fails because its anchor text appears 5 times. What are your two options?
3. Describe how to explore an unfamiliar codebase without reading every file.

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** An agent must find every test file in a project. Tests are spread across many folders and all end in `.test.tsx`. Which tool fits?

- **A.** Grep for the word "test".
- **B.** Read every file in the project.
- **C.** Bash with `ls` in the root folder.
- **D.** Glob with `**/*.test.tsx`.

**Q2.** An agent asked to explain the refund flow starts by reading all 400 files in the repository, and runs out of context. What's the better approach?

- **A.** Grep for the refund entry point, Read that file, then follow its imports one by one.
- **B.** Use a model with a bigger context window.
- **C.** Read the files in alphabetical order and stop at 200.
- **D.** Ask the developer to paste the relevant files into the chat.

**Q3.** Edit keeps failing on `return None`, which appears in many places in the file. What should the agent do?

- **A.** Retry the same Edit until it succeeds.
- **B.** Use Bash to delete the file.
- **C.** Include enough surrounding lines to make the match unique, or Read the file and Write the corrected version.
- **D.** Give up and tell the user the file can't be changed.

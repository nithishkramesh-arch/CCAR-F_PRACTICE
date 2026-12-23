# Day 18 (Thu Jan 14): Questions

Answer in your own words in `notes/`, then check: [Day 18 answers](day18-answers.md). Don't open the answers until you've written yours.

## Lesson 21 questions

*Lesson 21: Claude Code in CI/CD pipelines*

### Check yourself

In `notes/lesson21.md`, in your own words:

1. Why does a CI job hang without `-p`?
2. What's the difference between `--system-prompt` and `--append-system-prompt`?
3. Why shouldn't the session that wrote the code also review it?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your pipeline runs `claude "Analyze this pull request for security issues"`, and the job hangs forever. What's the correct fix?

- **A.** Set `CLAUDE_HEADLESS=true` before the command.
- **B.** Add the `--batch` flag.
- **C.** Add the `-p` flag.
- **D.** Redirect input from `/dev/null`.

**Q2.** After every new commit, the automated reviewer posts the same comments again, flooding the pull request. What's the best fix?

- **A.** Include the prior review findings in context and instruct Claude to report only new or still-unaddressed issues.
- **B.** Run the review only once per pull request.
- **C.** Delete all old comments before each review.
- **D.** Lower `--max-turns` to 1.

**Q3.** An automated test-generation job keeps suggesting tests that already exist, and many tests are low-value. What should you change?

- **A.** Use a bigger model.
- **B.** Ask for fewer tests.
- **C.** Run the job less often.
- **D.** Provide the existing test files in context, and document testing standards, valuable test criteria and fixtures in CLAUDE.md.

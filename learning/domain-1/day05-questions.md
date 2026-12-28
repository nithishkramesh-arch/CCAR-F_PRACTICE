# Day 5 (Mon Dec 28): Questions

Answer in your own words in `notes/`, then check: [Day 5 answers](day05-answers.md). Don't open the answers until you've written yours.

## Lesson 8 questions

*Lesson 8: Hooks, code that runs at fixed moments*

### Check yourself

In `notes/lesson8.md`, in your own words:

1. What’s the difference between PreToolUse and PostToolUse? Use the airport.
2. Why does the deny reason matter so much?
3. Why normalise dates in code instead of telling Claude “convert all dates before comparing”?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Three MCP tools return dates as a Unix timestamp, an ISO string and “22/12/2026”. The agent sometimes decides an order is late when it isn’t. What’s the most reliable fix?

- **A.** A system prompt telling Claude to convert all dates before comparing.
- **B.** A new `convert_date` tool that Claude can call when it notices a date.
- **C.** A PostToolUse hook that converts every date to one format before Claude sees it.
- **D.** Few-shot examples of correct date conversions.

**Q2.** Policy says refunds over $500 need a human. Refunds above that still slip through in about 2% of cases, despite a clear system prompt. What’s the fix?

- **A.** A PreToolUse hook on `process_refund` that denies amounts over $500 and tells the agent to escalate.
- **B.** Put the rule at the start and the end of the system prompt.
- **C.** A nightly job that reverses refunds over $500.
- **D.** A PostToolUse hook that warns the agent after a large refund.

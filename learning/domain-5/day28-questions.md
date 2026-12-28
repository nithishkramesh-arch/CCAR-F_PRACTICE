# Day 28 (Thu Jan 28): Questions

Answer in your own words in `notes/`, then check: [Day 28 answers](day28-answers.md). Don't open the answers until you've written yours.

## Lesson 30 questions

*Lesson 30: Passing errors up through a multi-agent system*

### Check yourself

In `notes/lesson30.md`, in your own words:

1. Name the four parts of structured error context.
2. What are the two opposite anti-patterns in error handling?

### Practice questions

**Q1.** The web search helper times out on a complex topic. Which way of reporting this back best enables recovery?

- **A.** Retry with backoff inside the helper, then return "search unavailable" if all retries fail.
- **B.** Return structured context: failure type, the attempted query, partial results and alternative approaches.
- **C.** Catch the timeout and return an empty result set marked as successful.
- **D.** Raise the timeout to a top-level handler that stops the whole research job.

## Lesson 31 questions

*Lesson 31: Context in big codebases and long sessions*

### Check yourself

In `notes/lesson31.md`, in your own words:

1. What are the signs of context degradation?
2. How does a manifest help after a crash?

### Practice questions

**Q1.** Two hours into exploring a large codebase, Claude Code starts giving inconsistent answers and refers to "typical patterns" rather than the specific classes it found earlier. What helps most?

- **A.** Run `/compact` and carry on, relying on the compacted summary to keep the key findings.
- **B.** Start a fresh session and ask Claude to rediscover the key classes quickly from scratch.
- **C.** Switch to a model with a larger context window and replay the session into it.
- **D.** Have Claude keep a scratchpad file of key findings and refer back to it, and delegate further searches to subagents.

**Q2.** A four-agent job crashes halfway, and everything must be redone from the start. What design prevents this next time?

- **A.** Each agent exports its state to a known location, and the coordinator loads a manifest on resume.
- **B.** Run all four agents in one long session, so its history records the progress.
- **C.** Wrap the job in a retry loop that restarts it automatically after any crash.
- **D.** Write every agent's output only at the very end, so no half-finished work remains.

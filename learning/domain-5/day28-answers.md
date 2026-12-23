# Day 28 (Thu Jan 28): Answers

Back to: [Day 28 questions](day28-questions.md) · [Day 28 lessons](day28-lessons.md)

## Lesson 30 answers

**Q1: B**

Structured context lets the coordinator decide whether to retry differently, try another source, or continue with partial results. A's generic status hides what was tried and found. C hides the failure entirely. D throws away all the work for one recoverable failure. This mirrors sample question 8 in your exam guide.

## Lesson 31 answers

**Q1: D**

A scratchpad preserves exact findings across context limits, and subagents keep verbose searching out of the main context. A lets drift get worse. B throws away valid work. C doesn't address the cause.

**Q2: A**

Saved state plus a manifest lets the coordinator resume from where each agent stopped. B makes context problems worse and still loses everything in a crash. C is unrelated. D is for latency-tolerant bulk requests, not stateful agents.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

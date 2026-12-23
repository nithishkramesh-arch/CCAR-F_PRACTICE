# Day 24 (Fri Jan 22): Questions

Answer in your own words in `notes/`, then check: [Day 24 answers](day24-answers.md). Don't open the answers until you've written yours.

## Lesson 26 questions

*Lesson 26: The Message Batches API*

### Check yourself

In `notes/lesson26.md`, in your own words:

1. Name two workloads that suit batches and one that never should.
2. What is `custom_id` for?
3. Your SLA is 30 hours and batches can take 24. How often must you submit, and why?

### Practice questions

**Q1.** Your manager wants to move both a blocking pre-merge check and an overnight technical-debt report to the Batches API for the 50% saving. What's the right call?

- **A.** Move both, and poll for results.
- **B.** Keep both synchronous to avoid ordering issues.
- **C.** Move only the overnight report; keep the pre-merge check synchronous.
- **D.** Move both, with a fallback to synchronous if a batch is slow.

**Q2.** 40 of 5,000 documents in a batch failed because they were too long for the context window. What's the best next step?

- **A.** Resubmit only those 40, identified by `custom_id`, split into chunks.
- **B.** Resubmit the whole batch.
- **C.** Resubmit the 40 unchanged.
- **D.** Switch all 5,000 to synchronous calls.

## Lesson 27 questions

*Lesson 27: Independent reviewers and multi-pass review*

### Check yourself

In `notes/lesson27.md`, in your own words:

1. Why does self-review in the same session miss issues?
2. What does a verification pass add?

### Practice questions

**Q1.** Claude generates a module, then in the same conversation you ask it to review the module. It finds almost nothing, but a human reviewer later finds three subtle bugs. What's the best improvement?

- **A.** Ask the same session to "review very critically".
- **B.** Have a second, independent instance review the code without the generator's reasoning.
- **C.** Turn on extended thinking in the same session.
- **D.** Ask the generator to write fewer lines.

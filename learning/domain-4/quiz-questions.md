# Domain 4 quiz: questions

Day 25 (Mon Jan 25). Eight exam-style questions across Lessons 22–27. Target: 7 of 8. Write your answer and why each other option is wrong, then check [the answers](quiz-answers.md).

**Q1.** A pull-request reviewer reports dozens of minor issues per PR, and developers have stopped reading its comments, including the real bugs. What's the best prompt change?

- **A.** "Only report issues you're confident about."
- **B.** Explicit criteria: report bugs and security issues; skip style and patterns used consistently in this codebase.
- **C.** "Be more conservative."
- **D.** Limit the reviewer to three comments per PR.

**Q2.** After a careful instruction rewrite, the agent's handling of borderline refund requests is still inconsistent. What should you add?

- **A.** 2–4 examples of borderline requests, showing the decision and why the alternatives were rejected.
- **B.** More capital letters in the instructions.
- **C.** A higher temperature.
- **D.** A rule to escalate every borderline request.

**Q3.** Your schema has three extraction tools for three document types, and the type of each incoming document is unknown. Some responses come back as plain text. What should you set?

- **A.** `tool_choice` forced to the first tool.
- **B.** `tool_choice` `auto`.
- **C.** `tool_choice` `any`.
- **D.** No tools; ask for JSON in the prompt.

**Q4.** Extracted invoices always parse as valid JSON, yet some put the tax amount in the discount field. What does this tell you?

- **A.** The JSON schema is broken.
- **B.** The model is too small.
- **C.** tool_use is unreliable.
- **D.** Schemas prevent syntax errors but not semantic errors; you need validation and retry with feedback.

**Q5.** A medical-form extractor keeps inventing a "referring doctor" when the form has none, because the field is required. What's the fix?

- **A.** Make the field nullable and instruct Claude to return `null` when the form doesn't contain it.
- **B.** Retry until the field looks real.
- **C.** Remove the field.
- **D.** Ask Claude to "never make things up".

**Q6.** You must process 50,000 archived contracts by next week and want to minimise cost. Nobody needs any single result quickly. What's the best approach?

- **A.** Synchronous calls in parallel, as fast as possible.
- **B.** Refine the prompt on a sample, then process the rest through the Message Batches API.
- **C.** Batch API immediately on all 50,000 with the current prompt.
- **D.** Process them one by one, synchronously, overnight.

**Q7.** Your agent needs to call a lookup tool in the middle of processing each document. Can you run it through the Batches API?

- **A.** Yes, the batch will pause for tool results.
- **B.** Yes, if you use `tool_choice` `any`.
- **C.** No: a batch request can't execute tools mid-request and continue the conversation.
- **D.** Yes, but only with forced tool selection.

**Q8.** A 14-file pull request gets a single-pass review with uneven depth and contradictory findings. What's the best fix?

- **A.** Per-file review passes for local issues, then a separate integration pass for cross-file data flow.
- **B.** A model with a bigger context window.
- **C.** Run it three times and keep only findings that appear at least twice.
- **D.** Require developers to submit smaller pull requests.

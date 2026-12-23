# Domain 1 quiz: questions

Day 8 (Thu Dec 31). Twelve exam-style questions across Lessons 1–10. Target: 10 of 12 (about 83%). Write your answer and why each other option is wrong, then check [the answers](quiz-answers.md).

**Q1 (1.1).** Your support agent sometimes returns a half-finished answer. The loop code ends with `if response.content[0].type == "text": return response`. What is the best fix?

- **A.** Raise the iteration cap from 5 to 20 so the agent has more room.
- **B.** Add to the system prompt: “Always finish calling tools before writing any text.”
- **C.** Continue while `stop_reason` is `"tool_use"` and return only when it is `"end_turn"`.
- **D.** Return only when the text contains the phrase “final answer”.

**Q2 (1.3).** The synthesis subagent’s report ignores everything the document-analysis subagent found. Both subagents report success. What is the most likely cause?

- **A.** The coordinator did not include the analysis output in the synthesis subagent’s prompt.
- **B.** The synthesis subagent lacks the document-analysis tools.
- **C.** The synthesis subagent’s `max_tokens` is too low.
- **D.** The subagents need a system prompt telling them to share memory.

**Q3 (1.3).** Research tasks take three times longer than expected. Logs show the coordinator issues one `Task` call, waits, then issues the next. How do you cut latency?

- **A.** Merge the three search subagents into one subagent with all the tools.
- **B.** Have the coordinator emit all independent `Task` calls in a single response.
- **C.** Switch the subagents to the Message Batches API.
- **D.** Give the coordinator a larger model.

**Q4 (1.5).** Policy says refunds over $500 need a human. The system prompt states this clearly, yet 3% of large refunds still go through. What should you do?

- **A.** Repeat the rule in capitals at the start and end of the system prompt.
- **B.** Add five few-shot examples of correct escalation.
- **C.** Run a nightly audit that reverses refunds over $500.
- **D.** Add a `PreToolUse` hook that denies `process_refund` above $500 and tells the agent to escalate.

**Q5 (1.5).** Three MCP tools return dates in different formats, and the agent sometimes compares them wrongly. What is the most reliable fix?

- **A.** A system prompt instruction to convert all dates before comparing.
- **B.** A `PostToolUse` hook that converts every date to ISO 8601 before the agent sees it.
- **C.** A new `convert_date` tool the agent can call when needed.
- **D.** Few-shot examples showing correct conversions.

**Q6 (1.4).** Human agents complain that after every escalation they must re-ask the customer for everything. They cannot see the AI conversation. What do you change?

- **A.** Escalate earlier in the conversation so less context is lost.
- **B.** Have the agent ask the customer to repeat the details to the human.
- **C.** Include the agent’s confidence score in the escalation.
- **D.** Escalate with a structured summary: customer ID, issue, root cause, amounts, actions taken, recommended action.

**Q7 (1.6).** An automated review of a 20-file pull request gives deep comments on some files, none on others, and contradicts itself across files. What is the best restructure?

- **A.** One pass per file for local issues, then a separate cross-file integration pass.
- **B.** Use a model with a larger context window.
- **C.** Add “be thorough and consistent across all files” to the prompt.
- **D.** Run the review three times and keep issues found at least twice.

**Q8 (1.6).** You must “add meaningful tests to a 10-year-old codebase with almost none”. How should the agent approach it?

- **A.** Process every file in alphabetical order with the same test template.
- **B.** Load the whole codebase into one prompt and ask for all the tests.
- **C.** Map the structure, find high-impact areas, make a prioritised plan, and adapt it as dependencies appear.
- **D.** Ask engineers to list every function that needs tests first.

**Q9 (1.7).** You resume yesterday’s investigation session. Overnight a teammate refactored 3 of the 200 files, and the agent now refers to functions that no longer exist. What is the best next step?

- **A.** Start a new session and re-explore all 200 files.
- **B.** Fork the session and continue in the fork.
- **C.** Run `/compact` to clear old context.
- **D.** Tell the resumed session exactly which 3 files changed and ask it to re-analyse them.

**Q10 (1.2).** Simple factual questions take 90 seconds because the coordinator always runs search, analysis, synthesis and report agents. What do you change?

- **A.** Cache the answers to past questions.
- **B.** Have the coordinator assess each query and invoke only the subagents it needs.
- **C.** Remove the report agent from the pipeline.
- **D.** Give every subagent a faster model.

**Q11 (1.4).** A customer writes about a late delivery and a double charge. The agent resolves the delivery and never mentions the charge. What is the best fix?

- **A.** Ask customers to open one ticket per issue.
- **B.** Escalate every multi-issue message to a human.
- **C.** Have the agent split the message into distinct issues, investigate each, then give one combined resolution.
- **D.** Raise `max_tokens` so the reply can be longer.

**Q12 (1.2).** To save time, the search subagent now sends results straight to the synthesis subagent. Since then, failures disappear silently and logs are incomplete. What do you do?

- **A.** Route all subagent communication back through the coordinator.
- **B.** Add logging inside each subagent.
- **C.** Have the synthesis subagent retry when input looks empty.
- **D.** Add a fifth subagent that monitors the others.

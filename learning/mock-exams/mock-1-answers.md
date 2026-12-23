# Mock exam 1: answer key

Back to [the questions](mock-1-questions.md).

Mark each question, then count your correct answers per domain in the score table at the end.

| Q | Answer | Domain | Task |
| --- | --- | --- | --- |
| 1 | **C** | 1 | 1.1 |
| 2 | **B** | 1 | 1.4 |
| 3 | **A** | 1 | 1.4 |
| 4 | **D** | 1 | 1.5 |
| 5 | **C** | 1 | 1.4 |
| 6 | **A** | 2 | 2.1 |
| 7 | **B** | 2 | 2.2 |
| 8 | **D** | 2 | 2.3 |
| 9 | **C** | 2 | 2.2 |
| 10 | **A** | 2 | 2.4 |
| 11 | **B** | 5 | 5.1 |
| 12 | **D** | 5 | 5.2 |
| 13 | **A** | 5 | 5.2 |
| 14 | **C** | 5 | 5.1 |
| 15 | **B** | 5 | 5.2 |
| 16 | **D** | 1 | 1.2 |
| 17 | **A** | 1 | 1.3 |
| 18 | **C** | 1 | 1.3 |
| 19 | **B** | 1 | 1.2 |
| 20 | **A** | 1 | 1.2 |
| 21 | **D** | 1 | 1.3 |
| 22 | **C** | 1 | 1.3 |
| 23 | **B** | 1 | 1.6 |
| 24 | **A** | 1 | 1.7 |
| 25 | **C** | 2 | 2.3 |
| 26 | **D** | 2 | 2.3 |
| 27 | **B** | 2 | 2.4 |
| 28 | **A** | 5 | 5.3 |
| 29 | **D** | 5 | 5.6 |
| 30 | **C** | 5 | 5.6 |
| 31 | **B** | 3 | 3.1 |
| 32 | **A** | 3 | 3.1 |
| 33 | **D** | 3 | 3.1 |
| 34 | **C** | 3 | 3.2 |
| 35 | **A** | 3 | 3.2 |
| 36 | **B** | 3 | 3.2 |
| 37 | **D** | 3 | 3.3 |
| 38 | **C** | 3 | 3.4 |
| 39 | **A** | 3 | 3.4 |
| 40 | **B** | 3 | 3.4 |
| 41 | **D** | 3 | 3.5 |
| 42 | **C** | 3 | 3.5 |
| 43 | **A** | 1 | 1.6 |
| 44 | **B** | 1 | 1.7 |
| 45 | **D** | 5 | 5.4 |
| 46 | **C** | 4 | 4.3 |
| 47 | **A** | 4 | 4.3 |
| 48 | **D** | 4 | 4.3 |
| 49 | **B** | 4 | 4.3 |
| 50 | **C** | 4 | 4.4 |
| 51 | **A** | 4 | 4.4 |
| 52 | **D** | 4 | 4.4 |
| 53 | **B** | 4 | 4.2 |
| 54 | **C** | 4 | 4.2 |
| 55 | **A** | 4 | 4.5 |
| 56 | **D** | 4 | 4.5 |
| 57 | **B** | 4 | 4.5 |
| 58 | **C** | 2 | 2.3 |
| 59 | **A** | 2 | 2.2 |
| 60 | **B** | 2 | 2.1 |

## Explanations

**Q1: C** · Task 1.1

The loop must send tool results back and keep going until Claude signals `end_turn`; only then is there a final answer. A and D treat the symptom without fixing the loop. B is a prompt workaround for a code bug.

**Q2: B** · Task 1.4

Irreversible financial actions need a deterministic check in code. A and C are prompt-based, so they still fail some of the time. D adds friction for every customer and still doesn't check ownership.

**Q3: A** · Task 1.4

Multi-concern messages should be decomposed, investigated and resolved together. B hurts first-contact resolution. C pushes the work onto the customer. D: reply length wasn't the problem; the other issues were never investigated.

**Q4: D** · Task 1.5

A PreToolUse hook stops the call before it happens and redirects to escalation, giving a guarantee. A is probabilistic. B lets the violation happen first. C runs after the refund has already gone through.

**Q5: C** · Task 1.4

Requiring structured fields in the tool schema guarantees the hand-off carries what the human needs. A is a vague instruction. B buries the facts in a long transcript. D escalates cases the agent could solve.

**Q6: A** · Task 2.1

Minimal descriptions are the root cause; expanding them with boundaries is the cheap, effective first step. B loses a useful distinction. C is a brittle workaround. D adds tokens without fixing the descriptions.

**Q7: B** · Task 2.2

A transient, retryable error lets the agent retry or tell the customer to wait, instead of announcing a permanent failure. A hides the failure. C is the wrong category. D gives noise, not a decision signal.

**Q8: D** · Task 2.3

Agents given tools outside their role misuse them; scope tools to the role. A is probabilistic while the tools remain. B is a hack. C still lets a support agent change inventory.

**Q9: C** · Task 2.2

No matching account is a valid empty result, not an access failure. A and B treat a successful search as an error. D is the wrong category; nothing was forbidden.

**Q10: A** · Task 2.4

Project `.mcp.json` shares the server through Git, and `${VAR}` keeps each person's token out of the repo. B isn't shared and stores secrets in plain text. C commits a secret. D: CLAUDE.md doesn't configure servers.

**Q11: B** · Task 5.1

Deadlines and promises are exactly what summaries lose; keep them in a case-facts block sent every turn. A eventually overflows the context. C still loses details over repeated summaries. D pushes the agent's job onto the customer.

**Q12: D** · Task 5.2

An explicit request for a human is honoured immediately, without investigating first. A, B and C all delay or override what the customer asked for.

**Q13: A** · Task 5.2

Multiple matches need disambiguation, not a guess. B could act on the wrong account. C escalates something one question can resolve. D is a risky data change no one asked for.

**Q14: C** · Task 5.1

Trim tool output to the relevant fields before it accumulates. A blocks legitimate lookups. B postpones the problem. D leaves the noise in context.

**Q15: B** · Task 5.2

Explicit criteria with examples fix unclear decision boundaries. A measures mood, which doesn't reflect case complexity. C relies on poorly calibrated self-confidence. D removes a needed safety valve.

**Q16: D** · Task 1.2

The coordinator should choose subagents by query complexity. A helps only repeated questions. B breaks complex queries. C speeds up wasted work instead of removing it.

**Q17: A** · Task 1.3

Subagents start with isolated context, so findings must be written into their brief. B duplicates work and blurs roles. C would truncate, not drop, one source. D: no prompt creates shared memory.

**Q18: C** · Task 1.3

A coordinator needs `"Task"` in its allowed tools to spawn subagents. A affects which subagent is chosen, not whether any can be. B and D don't explain why delegation never happens.

**Q19: B** · Task 1.2

Partition the research so each subagent covers a distinct area. A loses the parallel split. C wastes the cost before removing duplicates. D doesn't change the overlap.

**Q20: A** · Task 1.2

An iterative refinement loop (check for gaps, re-delegate, re-synthesise) targets uneven coverage. B adds volume, not coverage. C can't create findings that were never gathered. D doubles cost and still may miss the same area.

**Q21: D** · Task 1.3

Several Task calls in one response run in parallel. A is for non-urgent bulk jobs with up to 24-hour turnaround. B overloads one subagent. C doesn't change the one-at-a-time pattern.

**Q22: C** · Task 1.3

Briefing with goals and quality criteria lets subagents adapt. A grows an ever-longer procedure that still breaks on the next new case. B is arbitrary. D removes the quality bar entirely.

**Q23: B** · Task 1.6

Open-ended investigation needs dynamic decomposition based on findings. A, C and D are all still fixed pipelines that can't react to what's discovered.

**Q24: A** · Task 1.7

Forks share the research baseline but don't influence each other. B lets the first attempt bias the second. C throws away the research. D compares descriptions, not real attempts.

**Q25: C** · Task 2.3

A small scoped cross-role tool covers the frequent need; complex checks go through the coordinator. A makes every simple check slow. B keeps the misused tools. D breaks role separation.

**Q26: D** · Task 2.3

Replace a generic tool with a constrained one that validates its input. A is probabilistic. B finds problems only afterwards. C moves the risk to another subagent.

**Q27: B** · Task 2.4

MCP resources expose catalogues upfront, removing exploratory calls. A lets the waste continue. C floods the context with full contents. D is vague and gives no information.

**Q28: A** · Task 5.3

Structured error context with partial results lets the coordinator recover and the report mark gaps. B wastes 9 good analyses. C may never finish. D hides missing coverage.

**Q29: D** · Task 5.6

Attribution is lost when findings travel as prose without claim-source mappings. A, B and C don't explain why sources disappear between steps.

**Q30: C** · Task 5.6

Keep both values with attribution and dates; the difference may be change over time. A and D throw away information. B invents a figure no source reported.

**Q31: B** · Task 3.1

A personal preference belongs in user-level CLAUDE.md, which isn't shared. A and C apply it to the whole team. D: settings permissions enforce allow and deny rules, not preferences.

**Q32: A** · Task 3.1

A prohibition that must always hold needs an enforced permission rule. B is guidance only. C depends on someone remembering. D affects only code review.

**Q33: D** · Task 3.1

`/memory` shows which memory files are loaded, the first step in diagnosing inconsistent behaviour. A and B guess at a cause. C is destructive before you know the problem.

**Q34: C** · Task 3.2

Project commands in `.claude/commands/` are shared through version control. A is personal. B holds instructions, not commands. D configures MCP servers, not slash commands.

**Q35: A** · Task 3.2

`allowed-tools` limits what a skill can do while it runs. B isolates output but doesn't restrict tools. C prompts for arguments. D is guidance only.

**Q36: B** · Task 3.2

`argument-hint` prompts developers for a missing argument. A hides confusing output instead of preventing it. C picks the wrong table for most runs. D relies on people remembering.

**Q37: D** · Task 3.3

Path-scoped rules with globs apply wherever the files live, and load only when relevant. A is duplicated and hard to maintain. B always loads and relies on Claude inferring when it applies. C depends on manual invocation.

**Q38: C** · Task 3.4

A small, clear, single-file fix suits direct execution. A and B add ceremony with no benefit. D is a large change for a small bug.

**Q39: A** · Task 3.4

A design decision with infrastructure impact across services calls for planning first. B risks costly rework. C assumes the answer without exploring. D doubles the work and still hasn't evaluated the options.

**Q40: B** · Task 3.4

The Explore subagent isolates verbose discovery and returns a summary. A loses the findings. C doesn't free context. D skips the understanding the implementation needs.

**Q41: D** · Task 3.5

Test-driven iteration pins down the exact behaviour and shows precisely what's failing. A repeats what didn't work. B isn't a design problem. C gives up on automation.

**Q42: C** · Task 3.5

Concrete input and output examples communicate a transformation better than prose. A adds more of what failed. B suits unfamiliar design problems, not a known format. D adds indirection.

**Q43: A** · Task 1.6

Per-file passes plus an integration pass fix attention dilution. B doesn't make attention even. C suppresses real bugs that appear in only one run. D moves the burden to developers.

**Q44: B** · Task 1.7

Most context is still valid; name the changed files for targeted re-analysis. A wastes work. C copies stale context. D: Claude trusts the file contents already in its history.

**Q45: D** · Task 5.4

A scratchpad preserves exact findings across a long session. A doesn't fix the cause. B doesn't stop drift. C throws away valid work.

**Q46: C** · Task 4.3

tool_use with a JSON schema guarantees schema-compliant structure and removes syntax errors. A treats the symptom at extra cost. B and D are still probabilistic.

**Q47: A** · Task 4.3

`any` guarantees a tool call and lets Claude choose the right schema. B allows plain-text replies. C forces the wrong schema for two of three types. D brings back unstructured output.

**Q48: D** · Task 4.3

A nullable field lets Claude say the value isn't there, so it stops fabricating. A loses real PO numbers. B catches some fakes after the fact. C is vague while the schema still demands a value.

**Q49: B** · Task 4.3

`"other"` plus a detail field handles new types while keeping categories consistent. A loses consistency. C is impossible to complete. D lets important data go missing.

**Q50: C** · Task 4.4

Specific error feedback with the document and the failed attempt lets Claude correct itself. A repeats the mistake. B loses data. D costs more without saying what was wrong.

**Q51: A** · Task 4.4

When the information lives in a document you didn't provide, no retry can produce it. B wastes calls. C invites invented terms. D pushes Claude to fabricate.

**Q52: D** · Task 4.4

Comparing Claude's own sum with the stated total, plus a conflict flag, catches semantic errors schemas can't. A can't check arithmetic. B is unverified. C loses the check on the document's own total.

**Q53: B** · Task 4.2

Few-shot examples of varied document structures fix empty extractions where instructions alone failed. A pushes Claude to fabricate. C repeats without new information. D: the content already fits.

**Q54: C** · Task 4.2

When instructions alone give inconsistent format, examples of the exact output are the most effective fix. A adds more of what failed. B risks truncation. D doesn't show what correct looks like.

**Q55: A** · Task 4.5

Nobody needs results instantly, so batches give the 50% saving; refining on a sample first avoids paying for mass failures. B and C pay full price. D risks a costly mass resubmission.

**Q56: D** · Task 4.5

Worst case is wait time plus up to 24 hours of processing, which must stay within 36: at most 12 hours between submissions. A and B would breach the SLA. C works but isn't the longest safe gap.

**Q57: B** · Task 4.5

Resubmit only the failures, identified by `custom_id`, changed to fix the cause. A repays for successes. C repeats the same failure. D gives up the savings.

**Q58: C** · Task 2.3

Forced `tool_choice` guarantees that specific tool runs first; later steps continue in follow-up turns. A: list order doesn't control calls. B guarantees some tool, not this one. D is probabilistic.

**Q59: A** · Task 2.2

Structured errors separate retryable timeouts from non-retryable validation failures. B loses recovery from real transient failures. C wastes retries on invalid records. D doesn't change behaviour now.

**Q60: B** · Task 2.1

Rename and rewrite overlapping tools so each has one clear job. A adds tokens without fixing the overlap. C bypasses Claude's understanding. D: there's no learning between calls; the overlap stays.

## Score by domain

| Domain | Questions | Your correct | Target (80%) |
| --- | --- | --- | --- |
| 1 · Agentic Architecture | 16 | | 13 |
| 2 · Tools & MCP | 11 | | 9 |
| 3 · Claude Code | 12 | | 10 |
| 4 · Prompts & Structured Output | 12 | | 10 |
| 5 · Context & Reliability | 9 | | 7 |
| **Total** | **60** | | **48** |

A domain below its target is your revision priority: reread its revision notes and redo its quiz.

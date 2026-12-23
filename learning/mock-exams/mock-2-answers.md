# Mock exam 2: answer key

Back to [the questions](mock-2-questions.md).

Mark each question, then count your correct answers per domain in the score table at the end.

| Q | Answer | Domain | Task |
| --- | --- | --- | --- |
| 1 | **B** | 1 | 1.1 |
| 2 | **D** | 1 | 1.1 |
| 3 | **A** | 1 | 1.4 |
| 4 | **C** | 1 | 1.5 |
| 5 | **D** | 1 | 1.4 |
| 6 | **A** | 1 | 1.5 |
| 7 | **C** | 1 | 1.7 |
| 8 | **B** | 2 | 2.1 |
| 9 | **A** | 2 | 2.2 |
| 10 | **C** | 2 | 2.3 |
| 11 | **B** | 5 | 5.1 |
| 12 | **D** | 5 | 5.2 |
| 13 | **C** | 5 | 5.2 |
| 14 | **B** | 5 | 5.2 |
| 15 | **D** | 5 | 5.1 |
| 16 | **A** | 1 | 1.1 |
| 17 | **B** | 1 | 1.2 |
| 18 | **D** | 1 | 1.3 |
| 19 | **A** | 1 | 1.6 |
| 20 | **C** | 1 | 1.6 |
| 21 | **D** | 1 | 1.7 |
| 22 | **A** | 1 | 1.3 |
| 23 | **C** | 1 | 1.5 |
| 24 | **B** | 1 | 1.2 |
| 25 | **A** | 2 | 2.5 |
| 26 | **C** | 2 | 2.5 |
| 27 | **B** | 2 | 2.5 |
| 28 | **D** | 2 | 2.4 |
| 29 | **C** | 3 | 3.1 |
| 30 | **B** | 3 | 3.4 |
| 31 | **D** | 3 | 3.6 |
| 32 | **A** | 3 | 3.6 |
| 33 | **B** | 3 | 3.6 |
| 34 | **D** | 3 | 3.6 |
| 35 | **A** | 3 | 3.6 |
| 36 | **C** | 3 | 3.6 |
| 37 | **D** | 3 | 3.6 |
| 38 | **A** | 3 | 3.1 |
| 39 | **C** | 3 | 3.3 |
| 40 | **B** | 3 | 3.5 |
| 41 | **A** | 4 | 4.1 |
| 42 | **C** | 4 | 4.1 |
| 43 | **B** | 4 | 4.1 |
| 44 | **D** | 4 | 4.6 |
| 45 | **C** | 4 | 4.5 |
| 46 | **B** | 4 | 4.3 |
| 47 | **D** | 4 | 4.3 |
| 48 | **A** | 4 | 4.3 |
| 49 | **B** | 4 | 4.4 |
| 50 | **D** | 4 | 4.4 |
| 51 | **A** | 4 | 4.2 |
| 52 | **C** | 4 | 4.5 |
| 53 | **D** | 2 | 2.3 |
| 54 | **A** | 2 | 2.2 |
| 55 | **C** | 2 | 2.1 |
| 56 | **B** | 2 | 2.3 |
| 57 | **A** | 5 | 5.5 |
| 58 | **C** | 5 | 5.5 |
| 59 | **B** | 5 | 5.5 |
| 60 | **D** | 5 | 5.5 |

## Explanations

**Q1: B** · Task 1.1

The loop should end on `end_turn`; a cap is only a backstop, set well above healthy runs, that raises an error. A cuts off even more healthy work. C asks the model to fit an arbitrary limit. D risks an endless loop if the agent gets stuck.

**Q2: D** · Task 1.1

`stop_reason` is the reliable signal. A and C still parse natural language or length, which is unreliable. B fails because Claude often writes text and requests a tool in the same reply.

**Q3: A** · Task 1.4

Showing data to the wrong person needs a deterministic prerequisite gate. B is still probabilistic. C controls which tools are available, not their order. D depends on the customer.

**Q4: C** · Task 1.5

Normalising data in a PostToolUse hook removes the problem before the model reasons. A and B depend on Claude translating correctly every time. D adds calls Claude may forget to make.

**Q5: D** · Task 1.4

Decompose the request, verify once, and share that context across the issues. A hurts resolution. B pushes work onto the customer. C skips verification in a way that isn't enforced and could be exploited.

**Q6: A** · Task 1.5

A compliance rule needs a check that runs before the action. B is probabilistic. C lets violations happen and reverses them later. D runs after the credit is already issued.

**Q7: C** · Task 1.7

When old tool results are stale, a fresh session with a structured summary is more reliable than resuming. A and D trust or depend on stale context. B copies the stale results into the fork.

**Q8: B** · Task 2.1

A keyword-sensitive system-prompt line can override good descriptions; review and reword it. A doesn't explain a pattern tied to one instruction. C and D: description length and list order aren't how Claude picks tools.

**Q9: A** · Task 2.2

An expired warranty is a business-rule refusal: not retryable, and the customer needs a clear explanation. B wastes retries. C hides the refusal. D is the wrong category; the agent is allowed to check, the policy says no.

**Q10: C** · Task 2.3

Forced `tool_choice` guarantees the first call, then `auto` lets the conversation continue normally. A: list order doesn't decide calls. B forces some tool on every turn, even when Claude should just answer. D is probabilistic.

**Q11: B** · Task 5.1

A separate structured layer per issue keeps each issue's facts exact and apart. A makes the blending worse by losing more detail. C pushes the job onto the customer. D hurts first-contact resolution.

**Q12: D** · Task 5.2

When policy is silent on the specific request, escalation is the right trigger, even if the case looks simple. A and B decide something the policy doesn't cover. C pushes the decision onto the customer.

**Q13: C** · Task 5.2

Offering to resolve was right; once the customer repeats their wish for a human, escalate. A and B ignore the stated preference. D delays what the customer asked for.

**Q14: B** · Task 5.2

Self-reported confidence is poorly calibrated, so it's the least reliable signal. A, C and D are the three valid escalation triggers.

**Q15: D** · Task 5.1

Models handle the start and end of long inputs best; a key-rules summary up front and clear headers counter the lost-in-the-middle effect. A adds noise. B doesn't fix position effects. C may cut rules that matter.

**Q16: A** · Task 1.1

When each step depends on what was found, a model-driven agentic loop fits. B and D are pre-configured sequences that can't adapt. C dilutes attention and may not fit the codebase.

**Q17: B** · Task 1.2

Hub-and-spoke routing through the coordinator gives observability and consistent error handling. A scatters logs without central control. C adds complexity to fix a self-made problem. D can't tell failures from valid partial data.

**Q18: D** · Task 1.3

Subagents start with an empty context and don't remember their own earlier runs; pass the earlier findings in the prompt. A, B and C describe behaviour that doesn't exist.

**Q19: A** · Task 1.6

An open-ended task needs dynamic decomposition: map, prioritise, adapt. B ignores priorities. C dilutes attention and won't fit. D hands the discovery back to the engineer.

**Q20: C** · Task 1.6

Identical, predictable steps suit prompt chaining. A and B add unnecessary unpredictability. D overloads one call and dilutes attention.

**Q21: D** · Task 1.7

With 40% of files changed, old tool results are stale; start fresh with a structured summary. A trusts stale content. B re-reads so much that a fresh start is cleaner. C copies the stale state.

**Q22: A** · Task 1.3

The coordinator chooses subagents from their descriptions; vague descriptions cause misrouting. B loses useful specialisation. C is a brittle workaround. D doesn't fix descriptions that say almost nothing.

**Q23: C** · Task 1.5

A rule that must never break needs a PreToolUse hook that blocks the command. A is probabilistic. B finds violations after they happen. D runs after the damage is done.

**Q24: B** · Task 1.2

When every subagent succeeds but coverage is incomplete, the coordinator's decomposition is the root cause. A, C and D blame steps that did exactly what they were given.

**Q25: A** · Task 2.5

Finding files by name pattern across folders is Glob's job. B searches contents and matches many unrelated files. C wastes context. D lists only one folder.

**Q26: C** · Task 2.5

Finding text inside files is Grep's job. A matches file names, not contents. B is slow and may miss other folders. D is indirect and may not trigger the error.

**Q27: B** · Task 2.5

Edit needs unique anchor text; make it unique, or fall back to Read + Write. A repeats the failure. C is destructive. D gives up on a standard fix.

**Q28: D** · Task 2.4

When a built-in tool wins over a more capable MCP tool, the MCP tool's description should explain its value. A removes a useful tool. B only changes who has the server. C restricts instead of fixing the description.

**Q29: C** · Task 3.1

`@import` lets each package include only its relevant standards, keeping files short and maintainable. A loads everything everywhere. B duplicates text that drifts out of sync. D isn't shared with the team.

**Q30: B** · Task 3.4

A small change following an established pattern in one file suits direct execution. A, C and D add planning overhead with no benefit.

**Q31: D** · Task 3.6

`--output-format json` with `--json-schema` gives machine-parseable findings for automated comments. A relies on free text. B and C don't guarantee structure.

**Q32: A** · Task 3.6

Append keeps the default system prompt and adds your focus. B replaces the defaults. C and D shape the output, not the instructions.

**Q33: B** · Task 3.6

These flags cap agentic turns and spend, so Claude Code stops a runaway run itself. A is a request, not a limit. C changes format, not cost. D skips reviews you need.

**Q34: D** · Task 3.6

Including prior findings lets the reviewer skip what's already reported. A loses discussion history. B misses issues in later commits. C cripples the review.

**Q35: A** · Task 3.6

REVIEW.md holds review-only instructions. B applies to every task. C isn't shared or used in CI. D applies rules by path to all work, not only to reviews.

**Q36: C** · Task 3.6

An independent instance without the generator's reasoning catches more. A and B keep the same biased context. D removes a useful safety check.

**Q37: D** · Task 3.6

CI-invoked Claude Code gets project context from CLAUDE.md, so standards and fixtures documented there improve test quality. A and B reduce volume without improving quality. C doesn't provide the missing context.

**Q38: A** · Task 3.1

User-level files aren't shared and aren't present in CI; team conventions belong in the project CLAUDE.md. B is fragile and copies personal settings. C replaces the defaults. D: schemas shape output, not conventions.

**Q39: C** · Task 3.3

Glob-scoped rules apply wherever matching files live, and load only when relevant. A is hard to maintain. B always loads and relies on inference. D relies on manual invocation.

**Q40: B** · Task 3.5

Interacting issues should be fixed together in one detailed message. A keeps undoing each fix. C leaves a real problem. D is far more change than needed.

**Q41: A** · Task 4.1

Explicit categories of what to report and what to skip restore precision and trust. B and C are vague instructions that don't improve precision. D hides real bugs behind an arbitrary limit.

**Q42: C** · Task 4.1

General confidence instructions fail to improve precision compared with specific categorical criteria. A and B misdiagnose the problem as emphasis. D isn't a context problem.

**Q43: B** · Task 4.1

Concrete code examples for each level give a fixed reference for consistent classification. A doesn't define the levels. C loses useful information. D averages inconsistency instead of fixing it.

**Q44: D** · Task 4.6

A verification pass with per-finding confidence helps route limited reviewer attention. A wastes reviewer time on easy cases. B and C are unrelated to how likely a finding is to be wrong.

**Q45: C** · Task 4.5

Nightly test generation is non-blocking and latency-tolerant, the ideal batch workload. A and B block people who are waiting. D needs tool calls mid-request, which batches don't support.

**Q46: B** · Task 4.3

Valid structure doesn't guarantee correct meaning; semantic errors need validation with feedback. A: the schema works as designed. C misreads what tool_use guarantees. D doesn't explain fields being swapped.

**Q47: D** · Task 4.3

An `"unclear"` enum value gives an honest option for genuinely ambiguous documents. A loses consistency. B loses data the claims team needs. C forces exactly the wrong guesses you're seeing.

**Q48: A** · Task 4.3

Put format normalisation rules in the prompt alongside the schema. B rejects most real documents. C multiplies tools needlessly. D repeats inconsistency instead of defining the format.

**Q49: B** · Task 4.4

Format errors are exactly what retries with feedback fix. A and D: the information isn't in the source. C: the information doesn't exist in the document; the right answer is null.

**Q50: D** · Task 4.4

Claude needs the document, its previous attempt and the exact errors to correct itself. A repeats the same mistake. B lacks the source to fix from. C adds no information about what was wrong.

**Q51: A** · Task 4.2

Few-shot examples of informal measurements, including null cases, reduce hallucination where instructions alone failed. B forces invented numbers. C retries without new guidance. D doesn't add the missing guidance.

**Q52: C** · Task 4.5

The Batches API doesn't support multi-turn tool calling within a single request. A, B and D describe limits that don't exist.

**Q53: D** · Task 2.3

Too many tools, especially ones outside the role, degrade selection; keep only the agent's own few. A adds tokens without removing the confusion. B doesn't fix decision overload. C: order doesn't decide selection.

**Q54: A** · Task 2.2

A duplicate claim number is a business-rule failure that retrying can never fix. B wastes retries. C hides a real failure. D overreacts and blocks valid records.

**Q55: C** · Task 2.1

Split a do-everything tool into focused tools with clear contracts. A keeps the ambiguity. B moves the guessing into a parameter. D is far too generic and loses all structure.

**Q56: B** · Task 2.3

`any` guarantees a tool call while letting Claude choose the right extraction tool. A forces the wrong tool for other document types. C brings back unstructured output. D is still probabilistic.

**Q57: A** · Task 5.5

Aggregate accuracy can hide weak document types or fields; check segments before reducing review. B is still an aggregate. C is about capacity, not accuracy. D reacts only after harm is done.

**Q58: C** · Task 5.5

Limited review time should go where errors are most likely: low calibrated confidence and conflicting sources. A spreads effort evenly over easy cases. B and D are unrelated to error risk.

**Q59: B** · Task 5.5

Thresholds should be calibrated on labelled data where the right answers are known. A is arbitrary. C relies on the model's poorly calibrated self-assessment. D reacts late and only to visible errors.

**Q60: D** · Task 5.5

Ongoing stratified sampling of high-confidence outputs measures error rates and catches new patterns. A relies on customers finding errors. B misses errors among confident outputs. C waits for damage to show in the aggregate.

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

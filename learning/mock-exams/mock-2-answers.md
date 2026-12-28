# Mock exam 2: answer key

Back to [the questions](mock-2-questions.md).

Mark each question, then count your correct answers per domain in the score table at the end.

| Q | Answer | Domain | Task |
| --- | --- | --- | --- |
| 1 | **D** | 1 | 1.4 |
| 2 | **A** | 1 | 1.4 |
| 3 | **C** | 1 | 1.5 |
| 4 | **B** | 1 | 1.5 |
| 5 | **C** | 1 | 1.1 |
| 6 | **B** | 1 | 1.3 |
| 7 | **B** | 1 | 1.7 |
| 8 | **C** | 2 | 2.1 |
| 9 | **D** | 2 | 2.2 |
| 10 | **B** | 2 | 2.3 |
| 11 | **D** | 5 | 5.1 |
| 12 | **A** | 5 | 5.2 |
| 13 | **C** | 5 | 5.2 |
| 14 | **C** | 5 | 5.3 |
| 15 | **A** | 5 | 5.5 |
| 16 | **D** | 2 | 2.5 |
| 17 | **A** | 2 | 2.5 |
| 18 | **B** | 2 | 2.5 |
| 19 | **D** | 2 | 2.4 |
| 20 | **A** | 2 | 2.4 |
| 21 | **D** | 2 | 2.4 |
| 22 | **B** | 1 | 1.3 |
| 23 | **D** | 1 | 1.6 |
| 24 | **C** | 1 | 1.7 |
| 25 | **D** | 1 | 1.5 |
| 26 | **C** | 1 | 1.1 |
| 27 | **B** | 3 | 3.1 |
| 28 | **C** | 3 | 3.4 |
| 29 | **B** | 5 | 5.1 |
| 30 | **A** | 5 | 5.4 |
| 31 | **D** | 3 | 3.6 |
| 32 | **C** | 2 | 2.4 |
| 33 | **A** | 3 | 3.6 |
| 34 | **D** | 3 | 3.6 |
| 35 | **B** | 3 | 3.6 |
| 36 | **B** | 3 | 3.6 |
| 37 | **A** | 3 | 3.3 |
| 38 | **A** | 3 | 3.5 |
| 39 | **A** | 3 | 3.1 |
| 40 | **B** | 3 | 3.2 |
| 41 | **D** | 4 | 4.1 |
| 42 | **A** | 4 | 4.1 |
| 43 | **C** | 4 | 4.4 |
| 44 | **D** | 4 | 4.6 |
| 45 | **A** | 4 | 4.5 |
| 46 | **D** | 4 | 4.3 |
| 47 | **C** | 4 | 4.3 |
| 48 | **A** | 4 | 4.4 |
| 49 | **D** | 4 | 4.3 |
| 50 | **C** | 4 | 4.5 |
| 51 | **B** | 4 | 4.5 |
| 52 | **D** | 4 | 4.2 |
| 53 | **B** | 1 | 1.6 |
| 54 | **B** | 1 | 1.2 |
| 55 | **C** | 5 | 5.5 |
| 56 | **C** | 2 | 2.3 |
| 57 | **A** | 2 | 2.2 |
| 58 | **B** | 5 | 5.5 |
| 59 | **A** | 5 | 5.6 |
| 60 | **C** | 1 | 1.1 |

## Explanations

**Q1: D** · Task 1.4

Multi-concern messages should be decomposed, each issue investigated, and one reply should resolve them together (D). B needlessly hurts first-contact resolution. A pushes the work onto the customer. C: reply length wasn't the problem; two issues were never investigated.

**Q2: A** · Task 1.4

An ownership check that must always hold, on an action that's hard to reverse, belongs in code (A). B and D rely on the model following instructions. C catches typos that differ between the two entries, but not a wrong number typed consistently, and it doesn't check ownership at all.

**Q3: C** · Task 1.5

Use hooks for rules that need guaranteed compliance and can be checked deterministically; tone and when to make an offer are judgement, which the prompt handles (C). D: code can't judge friendliness. B: an identity prerequisite is a classic hook or gate case. A is the wrong way round.

**Q4: B** · Task 1.5

PostToolUse can replace a tool's result before Claude sees it, so the sensitive fields never enter the context (B). C still puts them in the context. A blocks identity lookups for most customers. D adds a warning but leaves the data in place.

**Q5: C** · Task 1.1

`max_tokens` means the output was cut off; the loop must handle it explicitly, not present it as finished (C). A ships broken replies. D confuses stop reasons. B limits helpful answers and still doesn't handle the case in the loop.

**Q6: B** · Task 1.3

Subagents start with only their brief, so it must carry the facts and the question (B). D spreads tools and still leaves the goal unstated. C passes noise instead of a clear task. A asks for more of the same unfocused output.

**Q7: B** · Task 1.7

When the earlier context is still valid, resuming the session is the simplest way to continue (B). C wastes the context and annoys the customer. D throws away detail for no reason: a stored session doesn't expire overnight, and a summary is the right move only when earlier facts have gone stale, which the stem rules out. A rebuilds by hand what resuming gives you directly.

**Q8: C** · Task 2.1

Tool descriptions and parameter schemas should state the expected input format with an example; that's the cheap fix for malformed inputs (C). A burns calls guessing. B adds tokens without fixing the interface, and points at the wrong behaviour. D pushes the job onto customers.

**Q9: D** · Task 2.2

A permission failure won't succeed on retry; saying so, and pointing to the right path, lets the agent escalate or explain instead of looping (D). C invites pointless retries. A turns a refusal into false information: the agent will tell the customer there are no bills. B says something failed but not why, so the agent retries a call that can never succeed.

**Q10: B** · Task 2.3

A narrowly scoped cross-role tool for a frequent, simple need removes the round trip without giving triage the whole billing toolset (B). C and D remove the role separation that keeps tool choice focused. A keeps the unnecessary delegation for a one-lookup question.

**Q11: D** · Task 5.1

Information buried in the middle of a long input is more easily missed; key facts belong at the start, and verbose context should be trimmed (D). C: a bigger window holds more text but doesn't stop facts in the middle of a long input from being missed. A removes the reliable source of facts. B labels the facts but doesn't fix where they sit in the input.

**Q12: A** · Task 5.2

Frustration alone isn't an escalation criterion; resolve what's within the agent's ability, acknowledge the customer, and honour a request for a human if they make one (A). C escalates a straightforward case. B ignores the customer's experience. D uses sentiment as the escalation trigger, which the guide calls unreliable: anger doesn't mean the agent can't solve the case.

**Q13: C** · Task 5.2

Inability to make progress is one of the standard escalation triggers, and the hand-off should carry what was tried (C). D gives the loop more room to repeat itself; more turns don't help when the agent isn't making progress. B abandons the customer. A blames the customer and repeats the loop.

**Q14: C** · Task 5.3

Partial results should be used, with the gap stated plainly, rather than either discarded or silently presented as complete (C). A throws away valid work. B turns a coverage gap into a false all-clear. D invents data and hides that it did.

**Q15: A** · Task 5.5

Self-reported confidence is poorly calibrated; routing thresholds should be set from labelled data, with ongoing sampling (A). D still trusts the same uncalibrated signal. C doesn't calibrate anything. B accepts a known 15% error rate without measuring it per segment.

**Q16: D** · Task 2.5

Glob matches file paths by pattern, which is exactly a find-files-by-name task (D). B searches file contents, which is slower here and also matches other YAML files. C: Read reads files, not directory listings. A floods the context with a recursive listing of a large repository.

**Q17: A** · Task 2.5

Edit needs a unique anchor; adding context makes it unique, and Read + Write is the fallback when that isn't practical (A). C changes three lines that shouldn't change. D guesses which occurrence is right. B: the limitation has standard workarounds.

**Q18: B** · Task 2.5

Incremental exploration, finding the entry point and following imports and calls, keeps context focused on what the question needs (B). C reads everything, just faster. A is a name-based guess that still reads too much and can miss the files in between. D pushes the agent's job back onto the engineer.

**Q19: D** · Task 2.4

Project `.mcp.json` is shared through version control, and `${VAR}` expansion keeps each person's credentials out of the repo (D). A isn't shared automatically. B commits a secret. C isn't shared through the repo, so everyone sets it up by hand.

**Q20: A** · Task 2.4

Personal or experimental servers belong in personal scope, which isn't shared with the team (A). D pushes a personal tool to everyone. B: CLAUDE.md holds instructions; it doesn't configure MCP connections. C commits personal tooling into the shared repo.

**Q21: D** · Task 2.4

Claude chooses tools from their descriptions; a minimal description loses to a familiar built-in tool. Explaining the tool's capabilities and when to use it fixes the root cause (D). A removes Grep's legitimate uses for code. C adds a new tool and merges two kinds of results without fixing why the agent misjudges `search_docs`. B is a blanket rule that will misroute code searches.

**Q22: B** · Task 1.3

A subagent knows only its brief; a vague brief gets a vague answer. Stating the goal, scope and output format directs the work (B). C throws away the context isolation that was the reason for the subagent. A triples the cost of the same vague brief. D loses the clean main context.

**Q23: D** · Task 1.6

Open-ended tasks benefit from understanding the system first and then prioritising, with the plan adapting to what's found (D). C spends effort on low-value code first. A parallelises without any prioritisation. B pushes the planning back onto the engineer.

**Q24: C** · Task 1.7

Sessions and forks capture conversation history; file edits are real and shared by anything working in that directory (C), so use separate worktrees or checkpoints for file-level isolation. A is the common misconception. B gets it backwards: a fork carries the conversation, not a separate copy of the disk. D invents a restriction: `fork_session` works with `query()` too, alongside `resume`.

**Q25: D** · Task 1.5

A rule that must never be broken needs a check that runs before the action and can block it (D). B is probabilistic. C and A detect the damage after it has happened.

**Q26: C** · Task 1.1

Each `tool_result` must answer a `tool_use` in the preceding assistant message, so Claude's response has to be kept in the history (C). A loses the pairing, and Claude can't tell which result answers which call. D throws away the reasoning so far. B misuses the system prompt.

**Q27: B** · Task 3.1

`/memory` is the guide's answer for checking which memory files are in use (B). Note for real use: in current Claude Code, `/memory` lists file locations, `/context all` shows what loaded, and a subdirectory `CLAUDE.md` like this one loads on demand when Claude reads a file in that folder (a `Loaded` line appears), so it won't be listed before that. C builds a custom tool to answer a question a built-in command already answers, and lists files that exist rather than files that loaded. A loads legacy-only rules into every session. D: `/init` creates or updates a `CLAUDE.md`; it doesn't report what is loaded, and could overwrite the conventions she's relying on.

**Q28: C** · Task 3.4

Plan mode fits multi-file changes with unknowns: explore, surface the risky cases, agree an approach, then execute (C). A and B discover the unsupported cases mid-change. D: plan mode is for exploring and designing; implementation happens after the plan is approved.

**Q29: B** · Task 5.1

A sliding window bounds the history, and a persistent facts block keeps what must survive (B). A keeps the cost and slowness and only delays overflow. C loses decisions the engineer is relying on. D still sends, and pays for, everything.

**Q30: A** · Task 5.4

Exported state plus a manifest lets a coordinator resume and inject each agent's saved progress after a crash (A). B depends on a session that may itself be lost or overloaded. D speeds the job up but still restarts from module 1 after a crash, so finished work is still redone. C makes a crash lose all of the work instead of some of it.

**Q31: D** · Task 3.6

Automation must distinguish a completed review from one that stopped early; the JSON result says which (D). B removes a safety limit. A keeps rerunning until something turns up, which biases toward noise. C still reports an incomplete review as a pass.

**Q32: C** · Task 2.4

For standard integrations, prefer an existing community MCP server and reserve custom servers for team-specific needs (C). A rebuilds what exists for a false reason. D hands broad shell and credential access to the reviewer. B works for one field but rebuilds an integration by hand and loses the tool interface.

**Q33: A** · Task 3.6

Giving the reviewer its prior findings lets it skip what's already been reported or fixed (A). C still re-reports unchanged issues and loses discussion threads. D misses problems that span commits. B never reviews the code that changes after opening.

**Q34: D** · Task 3.6

The project `CLAUDE.md` is the shared, versioned place for team standards, and it gives CI runs the same context as developers (D). B creates a second copy that drifts. C copies personal files around. A is far heavier than configuration and isn't how Claude Code is customised.

**Q35: B** · Task 3.6

Turn and budget limits bound a non-interactive run; a run that hits them should be flagged, not silently passed (B). A shortens each session but bounds neither the total time nor the total cost, and loses the cross-file view of the PR. C is a soft request. D skips review on exactly the changes most likely to contain problems.

**Q36: B** · Task 3.6

Allow rules pre-approve tools; they don't remove others. Restricting availability is what `--tools` and `--disallowedTools` are for (B). In `-p` mode, a call that needs approval is denied unless something approves it, but read-only commands and approved tools still run. C is the common misconception. D and A get the flag's meaning wrong.

**Q37: A** · Task 3.3

The glob decides when a rule loads; a glob that's too broad loads the rule in the wrong places (A). C loads the conventions everywhere. D keeps loading the rule and relies on a soft exception. B restructures the codebase to fit a misconfigured rule.

**Q38: A** · Task 3.5

Test-driven iteration, specifying expected behaviour including edge cases and then fixing against concrete failures, drives both coverage and correctness (A). B produces more of the same tests. D relies on uncalibrated self-assessment. C is a vague instruction.

**Q39: A** · Task 3.1

Scope instructions to where they apply, with a directory-level `CLAUDE.md` or a path-scoped rule (A). B turns the root file into a growing list of exceptions. C loses a real check in billing. D filters symptoms downstream instead of fixing the instruction.

**Q40: B** · Task 3.2

Project commands are shared through version control, so everyone gets the same on-demand review (B). D drifts as copies age. A applies a review checklist to every request, not just reviews. C is heavy and unrelated to working inside Claude Code.

**Q41: D** · Task 4.1

High false-positive categories erode trust in the accurate ones; disabling them while you fix them restores trust (D). B relies on poorly calibrated self-confidence. A and C still post the noise and keep eroding trust.

**Q42: A** · Task 4.1

Explicit criteria with examples per level make classification consistent (A). B keeps the scale undefined, just coarser. D adds reasoning on top of the same undefined scale. C adds cost and biases every rating upward.

**Q43: C** · Task 4.4

A structured pattern field makes dismissals analysable, so you can fix the exact instructions that misfire (C). B is slow, unstructured and depends on developer effort. D suppresses real findings blindly. A filters on consistency, not correctness, and doubles cost.

**Q44: D** · Task 4.6

Per-finding confidence, calibrated against labelled data, lets you route only doubtful findings to people (D). B gives up on targeting human effort. A filters by severity, which isn't accuracy. C is too coarse: one doubtful finding holds back all the good ones.

**Q45: A** · Task 4.5

Batches can take up to 24 hours with no latency guarantee, so they suit work nobody is waiting on, not a blocking check (A). D either blocks merges for hours or lets code merge unreviewed. C: batch requests can include tools. B is the wrong way round.

**Q46: D** · Task 4.3

An `"other"` value with a detail field keeps the field structured while handling unforeseen types, and `"unclear"` gives an honest answer for ambiguous ones (D). C loses the consistent categories downstream systems rely on. B formalises the forced misclassification. A rejects valid claims.

**Q47: C** · Task 4.3

Strict tool use guarantees schema-compliant input (required fields, types); it can't know whether the values are true to the document (C). B and A credit strict mode with semantic checking. D describes plain tool use without strict mode; strict mode also enforces required fields and types.

**Q48: A** · Task 4.4

Tracking where failures come from turns retries into systematic fixes, such as few-shot examples for the problem layout (A). D spends more on the same mistake. B adds a schema to maintain per insurer without addressing why Claude misreads the footer layout; a few examples of that layout do. C accepts wrong numbers in a system that pays money.

**Q49: D** · Task 4.3

Normalisation rules belong in the prompt alongside the schema, with examples for the tricky cases, and validation still catches what slips through (D). C guesses at ambiguous formats like 03/04 with no check. A doubles the cost and still fails when both calls make the same mistake on an ambiguous date like 03/04. B retries without useful feedback.

**Q50: C** · Task 4.5

The SLA must cover the wait before submission plus up to 24 hours of processing, so submissions need to happen at least every 6 hours, and every 4 leaves a margin (C). D: a claim arriving just after midnight waits nearly 24 hours before submission. A breaks the SLA. B: a claim arriving just after a submission waits nearly 12 hours, plus up to 24 hours of processing, which can reach 36 hours and break the SLA.

**Q51: B** · Task 4.5

Testing the prompt on a sample first maximises first-pass success and avoids paying to resubmit large volumes (B). C pays for the failures twice. A costs twice as much per request and still tests on everything. D splits the same untested prompt into more pieces.

**Q52: D** · Task 4.2

Few-shot examples of varied document structures teach the model to generalise across layouts better than descriptions (D). C is more prose. B is brittle across real-world layouts. A multiplies schemas for the same data and still doesn't show what good extraction looks like.

**Q53: B** · Task 1.6

Breaking a large document into focused passes plus an integration pass avoids attention dilution and catches cross-section problems (B). D: output room isn't the problem. A ignores the middle on purpose. C repeats the same flawed single pass.

**Q54: B** · Task 1.2

Checking coverage against the full set of inputs is the coordinator's job; subagents only see their own work (B). D collects whatever arrives but still never checks that every document has a result. C: subagents can't know about documents they never received. A multiplies cost and creates conflicting results to reconcile.

**Q55: C** · Task 5.5

A useful hand-off points the human straight at what needs checking, with the evidence, so they don't redo the whole extraction (C). B buries the key facts. D says how worried to be but not which fields to check or where to look, so the adjuster still re-reads everything. A is unstructured and may smooth over the uncertain values.

**Q56: C** · Task 2.3

Forcing a named tool guarantees that specific extraction runs (C). B allows text replies. D guarantees some tool call, but not which one when several tools are offered. A disables tool use and loses parsed, schema-shaped output.

**Q57: A** · Task 2.2

Saying it's a validation problem, and what valid input looks like, lets the agent fix the input or flag the document instead of retrying blindly (A). D invites identical retries. B hides a data problem as a valid result. C still gives no reason and blocks valid follow-up calls.

**Q58: B** · Task 5.5

Sampling auto-accepted output by segment is how you detect new error patterns and drift (B). D relies on self-assessment. A already happens through routing and says nothing about the auto-accepted fields. C changes routing on a schedule without measuring anything, so it can't tell whether accuracy has actually drifted.

**Q59: A** · Task 5.6

Field-level provenance and explicit conflict flags make every value traceable and disagreements visible (A). C explains nothing. D stores everything but links nothing to the specific claim. B resolves conflicts silently with a guess.

**Q60: C** · Task 1.1

The model's `stop_reason` is the reliable completion signal; assuming a fixed last step breaks as soon as anything goes differently (C). A: tool order in the array doesn't control when Claude calls a tool, and the last-tool assumption still breaks on errors or extra lookups. D is a prompt instruction, so it can't make a fixed last step a reliable exit. B: text can appear alongside tool calls.

## Score by domain

| Domain | Questions | Your correct | Target (80%) |
| --- | --- | --- | --- |
| 1 · Agentic Architecture | 15 | | 12 |
| 2 · Tools & MCP | 12 | | 10 |
| 3 · Claude Code | 11 | | 9 |
| 4 · Prompts & Structured Output | 12 | | 10 |
| 5 · Context & Reliability | 10 | | 8 |
| **Total** | **60** | | **48** |

A domain below its target is your revision priority: reread its revision notes and redo its quiz.

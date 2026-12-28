# Mock exam 1: answer key

Back to [the questions](mock-1-questions.md).

Mark each question, then count your correct answers per domain in the score table at the end.

| Q | Answer | Domain | Task |
| --- | --- | --- | --- |
| 1 | **A** | 1 | 1.1 |
| 2 | **D** | 1 | 1.4 |
| 3 | **B** | 1 | 1.5 |
| 4 | **C** | 1 | 1.5 |
| 5 | **D** | 1 | 1.4 |
| 6 | **B** | 1 | 1.7 |
| 7 | **C** | 2 | 2.1 |
| 8 | **D** | 2 | 2.2 |
| 9 | **B** | 2 | 2.2 |
| 10 | **C** | 2 | 2.3 |
| 11 | **B** | 5 | 5.1 |
| 12 | **B** | 5 | 5.1 |
| 13 | **A** | 5 | 5.2 |
| 14 | **D** | 5 | 5.2 |
| 15 | **A** | 5 | 5.2 |
| 16 | **C** | 1 | 1.2 |
| 17 | **A** | 1 | 1.2 |
| 18 | **D** | 1 | 1.2 |
| 19 | **C** | 1 | 1.3 |
| 20 | **B** | 1 | 1.3 |
| 21 | **D** | 1 | 1.3 |
| 22 | **C** | 1 | 1.6 |
| 23 | **D** | 1 | 1.6 |
| 24 | **D** | 1 | 1.1 |
| 25 | **B** | 5 | 5.3 |
| 26 | **B** | 2 | 2.1 |
| 27 | **C** | 2 | 2.4 |
| 28 | **A** | 5 | 5.6 |
| 29 | **A** | 4 | 4.6 |
| 30 | **A** | 4 | 4.2 |
| 31 | **C** | 3 | 3.1 |
| 32 | **D** | 3 | 3.1 |
| 33 | **D** | 3 | 3.1 |
| 34 | **D** | 3 | 3.2 |
| 35 | **B** | 3 | 3.2 |
| 36 | **B** | 3 | 3.3 |
| 37 | **A** | 3 | 3.3 |
| 38 | **A** | 3 | 3.4 |
| 39 | **A** | 3 | 3.4 |
| 40 | **C** | 3 | 3.5 |
| 41 | **A** | 3 | 3.5 |
| 42 | **C** | 3 | 3.6 |
| 43 | **C** | 5 | 5.4 |
| 44 | **D** | 5 | 5.4 |
| 45 | **B** | 1 | 1.7 |
| 46 | **D** | 4 | 4.3 |
| 47 | **B** | 4 | 4.3 |
| 48 | **B** | 4 | 4.3 |
| 49 | **A** | 4 | 4.4 |
| 50 | **B** | 4 | 4.4 |
| 51 | **C** | 4 | 4.4 |
| 52 | **C** | 4 | 4.5 |
| 53 | **A** | 4 | 4.5 |
| 54 | **C** | 4 | 4.1 |
| 55 | **B** | 4 | 4.2 |
| 56 | **D** | 2 | 2.5 |
| 57 | **D** | 2 | 2.1 |
| 58 | **A** | 2 | 2.3 |
| 59 | **C** | 2 | 2.3 |
| 60 | **A** | 5 | 5.5 |

## Explanations

**Q1: A** · Task 1.1

The loop's control signal is `stop_reason`, not the presence of text: Claude often writes a short sentence before a tool call (A). B tries to change model behaviour to fit a buggy loop, and will still fail sometimes. D parses natural language, which is brittle. C runs the tools but never lets Claude read the results and answer.

**Q2: D** · Task 1.4

A required ordering for an irreversible financial action needs a programmatic prerequisite (D); the error tells Claude what to do next. A and B are still prompt-based, so they reduce but don't eliminate misses. C: temperature doesn't turn a soft instruction into a guarantee.

**Q3: B** · Task 1.5

PreToolUse runs before the call and can deny it deterministically; the deny reason turns the block into a redirect (B). C runs after the refund has already happened. A is probabilistic. D enforces the rule but escalates every small refund, which destroys first-contact resolution.

**Q4: C** · Task 1.5

PostToolUse can replace a result before Claude sees it (C), so the agent only ever reasons about one format. B leaves the messy values in place and still relies on Claude converting correctly. A: the backends can't change, and input rewriting doesn't change output formats. D is the probabilistic version of the same reminder.

**Q5: D** · Task 1.4

A hand-off must stand on its own, and required schema fields make sure the key facts are always there (D). B gives the human everything but makes them dig for the few facts that matter. A is a vague instruction into a free-text field, so quality varies. C changes how often you escalate, not the quality of the hand-off.

**Q6: B** · Task 1.7

When earlier tool results are stale, a fresh session with an injected summary keeps the useful context and drops the outdated data (B). A keeps the wrong status in context, and the agent may act on it. D: forking copies the history, stale results included; it doesn't refresh anything. C throws away useful context and annoys the customer.

**Q7: C** · Task 2.1

An ambiguous tool name plus a vague description is the root cause; a precise name and a description with a clear boundary fix selection (C). D is a brittle rule that breaks real account-status questions. A hides the ambiguity by making one tool do two jobs. B rewrites customer messages instead of fixing the tool interface.

**Q8: D** · Task 2.2

In MCP, `isError` belongs on the tool result envelope; inside the normal JSON it's just text in a successful result (D). The structured details then let Claude decide what to do. A and C keep the failure disguised as a success and rely on Claude spotting it. B turns a recoverable failure into a crash.

**Q9: B** · Task 2.2

An empty result from a working search is a valid answer; an access failure is an error and should say whether retrying can help (B). C and A treat a valid "no match" as a failure and send the agent down the wrong path. D wastes retries on genuine no-match cases and still can't tell the two apart.

**Q10: C** · Task 2.3

Agents use the tools they are given; scoping tools to the role removes the misuse at its source (C). B and A keep the dangerous tool available and hope Claude declines it. D: `auto` is already the default and is exactly the setting under which the misuse happens.

**Q11: B** · Task 5.1

Facts that must stay exact belong outside the summarised history, in a block that is sent with every call (B). D just moves the problem: long contexts lose detail in the middle and eventually overflow. C is still probabilistic summarisation. A pushes the agent's memory problem onto the customer.

**Q12: B** · Task 5.1

Trimming verbose tool output to the relevant fields keeps context small and clear, and per-order records stop details blending (B). C keeps the noise and only delays the problem. A leaves the 40 fields in context, so they still take space and attention. D pushes complexity onto the customer and hurts resolution.

**Q13: A** · Task 5.2

An explicit request for a human should be honoured immediately, with whatever summary already exists (A). D and C override the customer's clear request to protect a metric. B adds a hurdle, and sentiment isn't the criterion here; the request itself is.

**Q14: D** · Task 5.2

With several matches, the agent should ask for more identifying information rather than guess (D). C is a heuristic guess on an irreversible action. B harms two other customers. A escalates something the agent can resolve with one question, hurting first-contact resolution.

**Q15: A** · Task 5.2

When policy is silent or ambiguous, the agent should escalate rather than make up policy (A). B and C both invent a rule, in opposite directions. D sidesteps the actual request and only works if the store's own price happens to drop.

**Q16: C** · Task 1.2

Splitting the work into distinct, covering slices is the coordinator's job; subagents can't see each other's work (C). D: subagents have no shared view to check. B hides the duplicate work but not the missing coverage. A doesn't give subagents information they don't have.

**Q17: A** · Task 1.2

A coordinator should select subagents dynamically based on what the request needs (A). B pushes routing logic into a subagent and still runs the pipeline. D makes unnecessary work faster, not unnecessary. C adds a classifier but still sends everything through the full pipeline.

**Q18: D** · Task 1.2

Iterative refinement: the coordinator checks the result against the goal and re-delegates for specific gaps (D). B produces more of the same coverage. A admits the problem without fixing it. C repeats the same decomposition, so the same gaps are likely.

**Q19: C** · Task 1.3

A subagent starts with only what its brief contains; it doesn't inherit the coordinator's conversation (C). Here the brief contains no findings at all. B would let it invent new research instead of using what was found. A misreads an information problem as a capability problem. D isn't supported by anything in the scenario.

**Q20: B** · Task 1.3

Independent subagent calls can be issued together in one coordinator response and run in parallel (B). A changes what each subagent can do and may cut its work short. C loses the focused contexts. D: batches can take up to 24 hours and offer no latency guarantee, so they suit work nobody is waiting for, not interactive runs.

**Q21: D** · Task 1.3

The coordinator picks subagents from their descriptions; the prompt is only read by the subagent once it's already been chosen (D). A strengthens the wrong text. B cripples the agent and still lets the coordinator misroute work. C tries to fix routing at the receiving end.

**Q22: C** · Task 1.6

Prompt chaining suits predictable, repeatable steps; dynamic decomposition suits open-ended investigation where findings shape the next step (C). B and D apply one pattern everywhere. A swaps the two.

**Q23: D** · Task 1.6

Splitting large reviews into focused passes plus an integration pass avoids attention dilution (D). A: output room wasn't the limit; attention across a long input was. B moves the problem around. C asks for a behaviour the single-pass design makes unreliable.

**Q24: D** · Task 1.1

`stop_reason` is the reliable completion signal; text patterns are not, and the iteration cap is a backstop for bugs (D). A assumes the model always phrases things the same way. C makes the cap the main exit and can cut real work short. B ignores follow-up tasks and the coordinator's own synthesis step.

**Q25: B** · Task 5.3

Recover locally from what can be fixed locally, and propagate only unresolved failures, with context the coordinator can act on (B). C turns cheap local retries into expensive re-plans. A hides failures as empty successes. D throws away all the work over a recoverable problem.

**Q26: B** · Task 2.1

Near-identical names and descriptions cause selection confusion; distinct names plus clear descriptions fix it (B). C works around unclear tools with examples. D: order isn't a selection mechanism. A merges two jobs and relies on a magic word.

**Q27: C** · Task 2.4

MCP resources let agents see what content exists without exploratory tool calls (C). B blocks the symptom and can stop real searches. D is a soft request that doesn't give agents the information they're looking for. A floods every context with content most tasks don't need.

**Q28: A** · Task 5.6

Conflicting values should be kept with their provenance and the conflict annotated, so readers can judge (A). D silently picks a winner. B invents a number neither source supports. C discards useful, attributable information.

**Q29: A** · Task 4.6

A model reviewing its own work in the same context tends to share its earlier assumptions; an independent instance is more likely to catch problems (A). D, B and C all keep the self-review in the same context, and self-reported confidence is poorly calibrated.

**Q30: A** · Task 4.2

For consistent formatting, a few concrete examples work better than descriptions, and including the edge case shows how to handle it (A). D is a stronger version of the vague instruction that already failed. C can't reliably attach sources to claims. B is more prose of the kind that was already interpreted inconsistently.

**Q31: C** · Task 3.1

User-level instructions in `~/.claude/CLAUDE.md` apply only to that user and aren't shared through version control; team rules belong in the project `CLAUDE.md` (C). A gets the sharing backwards: local files are personal by design. D invents a caching problem. B: Claude Code finds the project file from subfolders too, and this wouldn't explain why one person always gets it.

**Q32: D** · Task 3.1

Package-level `CLAUDE.md` files that `@import` only the relevant topic files give each area exactly the standards it needs (D). B keeps the whole file in every session and hopes Claude applies a soft scope. C: Claude Code doesn't load arbitrary `CLAUDE-*.md` files as project memory. A creates duplicates that drift out of sync.

**Q33: D** · Task 3.1

Files in subdirectories load on demand, when Claude reads or edits files there (D), which is what keeps unrelated rules out of other sessions. C and A misdescribe when these files load. B: importing it from the root would load the billing rules into every session, the opposite of what the per-folder file is for.

**Q34: D** · Task 3.2

Personal variants belong in `~/.claude/skills/` under a different name, so the team's skill is untouched and there's no ambiguity about which one runs (D). C changes it for everyone. A: a skill folder has one `SKILL.md`. B: `paths:` limits when a skill loads by which files Claude is working on, not by whose machine it is, so it can't target one person.

**Q35: B** · Task 3.2

`context: fork` runs the skill in an isolated context, so the verbose exploration never enters the main conversation (B). A is about which tools run without permission prompts, not where the output goes. D only shows the expected argument in autocomplete. C: a skill can't delete earlier messages from the main conversation.

**Q36: B** · Task 3.3

Rules in `.claude/rules/` without a `paths` field load unconditionally; adding a glob scopes them to matching files (B). D gets the mechanism backwards: `paths` is exactly how rules are scoped, and a root `CLAUDE.md` section loads everywhere too. A and C invent behaviours.

**Q37: A** · Task 3.3

Path-scoped rules shine for conventions that cut across folders, such as all test files or all `*.tf` files wherever they are (A); for one folder, a directory `CLAUDE.md` works equally well. D and B invent behaviours. C is wrong: rules are instructions loaded into context, like `CLAUDE.md`, not enforced settings.

**Q38: A** · Task 3.4

Large, multi-file changes with real design choices and unknown dependencies are exactly what plan mode is for: explore first, agree an approach, then implement (A). C and B commit to edits before anyone understands the differences between services. D throws away Claude's help with the implementation for no benefit.

**Q39: A** · Task 3.4

Direct execution fits clear, well-scoped changes; plan mode earns its cost when there are design choices, many files or unknowns (A). C wastes time with no benefit. B confuses permission modes with planning and still produces plans nobody reads. D mixes unrelated changes, which makes review harder.

**Q40: C** · Task 3.5

When prose descriptions are interpreted inconsistently, concrete input/output examples are the most effective way to show the transformation (C). D changes nothing that matters. B changes the tool without clarifying what correct output is. A is more of the same prose that already produced inconsistent results.

**Q41: A** · Task 3.5

The interview pattern surfaces design considerations you may not have anticipated before any code is written (A). C bakes in decisions you haven't made. D relies only on the considerations you already know about, which is the gap. B: existing tests don't cover the undecided behaviours, so they can't choose between designs.

**Q42: C** · Task 3.6

In `-p` mode, `--output-format json` with `--json-schema` gives machine-readable output validated against a schema, which is what a parser needs (C). A is a soft request that can't guarantee format. D removes the automation. B patches the parser around unpredictable output instead of making the output predictable.

**Q43: C** · Task 5.4

Saving key findings outside the conversation, then compacting or starting fresh from that file, keeps what matters and clears the noise (C). D keeps the overloaded context and fills it further. B carries the same noise into a bigger window. A throws away an hour of valid findings.

**Q44: D** · Task 5.4

A subagent can explore verbosely in its own context and return a concise summary, so the main session stays focused (D). C is the problem described. A guesses from names instead of reading the code. B brings all the verbose output back into the main session anyway, with a lot of manual work.

**Q45: B** · Task 1.7

`--resume` with a session name continues that specific session, and nothing has gone stale since (B). A is wrong: sessions persist. D: `--continue` resumes the most recent session; it doesn't take a name or fork. C: a new session has no memory of a previous conversation.

**Q46: D** · Task 4.3

A required-but-nullable field forces Claude to address the field while giving it an honest way to say "not present" (D). The guide calls this making fields "optional (nullable)"; in JSON Schema terms that means a type that allows `null`. C lets Claude drop the field silently, so you can't tell "absent" from "forgotten". A is a soft instruction against the pressure the schema itself creates. B catches one pattern of invention and rejects genuine 30-day terms.

**Q47: B** · Task 4.3

Without strict mode, required fields and types strongly guide Claude but aren't enforced; `"strict": true` makes the input follow the schema (B). C is the same guidance in prose. A gives up tool use and reintroduces JSON syntax errors. D: temperature doesn't turn guidance into a guarantee.

**Q48: B** · Task 4.3

`any` guarantees a tool call while letting Claude pick the right schema for an unknown document type (B). C forces the wrong schema for two document types. A is still probabilistic. D triples the cost, and "most fields filled" rewards schemas that invite invented values.

**Q49: A** · Task 4.4

Effective retries give Claude the source, its previous attempt and the specific error, so it can find and fix the mistake (A). D retries blind. B removes the document, so Claude can't check anything. C sends known-bad data downstream.

**Q50: B** · Task 4.4

Retries help with format or structural mistakes, not with information that's missing from the source (B). D and C waste calls and reward invention. A turns a validation loop into a fabrication loop.

**Q51: C** · Task 4.4

Keeping the stated value, a computed value and an explicit conflict flag preserves the evidence and makes the inconsistency visible (C). D silently overwrites what the document says. B moves the check downstream without flagging it for review. A throws away the printed total, which is the evidence of the inconsistency.

**Q52: C** · Task 4.5

Batches cost less but can take up to 24 hours with no latency guarantee, so they fit overnight work that nobody is waiting on (C). A makes clerks wait up to a day. D: batch requests can include tools and tool use. B is the wrong way round.

**Q53: A** · Task 4.5

`custom_id` is how results are matched to requests, since order isn't guaranteed; only failures are resubmitted, after fixing what caused them (A). B and D match by position, which is wrong here; B also wastes 4,880 successful results, and D drops real documents. C repeats requests that may keep failing for the same reason.

**Q54: C** · Task 4.1

Explicit criteria about what to report, and what not to, reduce false positives far more than vague instructions (C). B is another vague instruction, and self-assessed confidence is unreliable. A filters on wording, not substance. D keeps the noise and only reorders it.

**Q55: B** · Task 4.2

Few-shot examples of the varied and edge-case phrasings generalise better than longer prose (B). D is more of what already fails. C gives up on the structured field downstream systems need. A rewrites the source text and breaks on cross-references.

**Q56: D** · Task 2.5

Glob matches paths by pattern; Grep searches contents (D). A searches contents to find names, then reads everything in full. B: Read reads files, not directory listings, and Glob doesn't search contents. C floods the context and misuses Edit, which changes files.

**Q57: D** · Task 2.1

Overlapping tools with indistinct purposes cause selection confusion; consolidate or differentiate them (D). A admits the overlap without resolving it. B doubles calls to work around a design problem. C makes the inconsistency systematic.

**Q58: A** · Task 2.3

Forcing a specific tool guarantees the first step; switching back to `auto` lets Claude choose the next steps from what it found (A). B guarantees some tool, not this one. D never lets Claude call the enrichment tools. C: list order doesn't control which tool is called first.

**Q59: C** · Task 2.3

On models that reject forced tool choice, the docs recommend `auto` plus asking for the tool, with strict tool use for schema-matching inputs, and checking for the `tool_use` block (C). B: the request is invalid for that model, so it fails every time. D gives up tool use and its parsed output. A: batch requests take the same parameters and get the same error.

**Q60: A** · Task 5.5

Aggregate accuracy can hide a weak segment; validate by document type and field before automating each one (A). B lets the 72% segment flow through unchecked. C throws away the gains where accuracy is proven. D relies on uncalibrated self-ratings instead of the labelled data you already have.

## Score by domain

| Domain | Questions | Your correct | Target (80%) |
| --- | --- | --- | --- |
| 1 · Agentic Architecture | 16 | | 13 |
| 2 · Tools & MCP | 10 | | 8 |
| 3 · Claude Code | 12 | | 10 |
| 4 · Prompts & Structured Output | 12 | | 10 |
| 5 · Context & Reliability | 10 | | 8 |
| **Total** | **60** | | **48** |

A domain below its target is your revision priority: reread its revision notes and redo its quiz.

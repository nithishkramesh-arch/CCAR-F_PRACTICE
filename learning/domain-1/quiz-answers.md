# Domain 1 quiz: answers

Back to [the questions](quiz-questions.md).

**Q1: C**

Claude often writes text and requests a tool in the same turn, so text is not a completion signal; `stop_reason` is. A treats a cap as the stopping rule. B is probabilistic and fights normal model behaviour. D parses natural language, a listed anti-pattern.

**Q2: A**

Subagents start with isolated context and don't inherit the coordinator's conversation, so findings must be passed explicitly. B would make synthesis redo analysis and break separation of roles. C would truncate output, not drop one source. D: no prompt creates shared memory.

**Q3: B**

Multiple `Task` calls in one response run in parallel. A overloads one agent with tools and loses focus. C has up to a 24-hour window and suits non-blocking jobs only. D doesn’t change the sequential pattern.

**Q4: D**

A compliance rule needs a deterministic guarantee, which only code gives. A and B are still probabilistic. C lets the violation happen and harms customers after the fact.

**Q5: B**

Normalising in code removes the problem before the model reasons. A and D rely on the model getting it right each time. C adds calls the agent may forget to make.

**Q6: D**

The human lacks the transcript, so the hand-off must carry the facts. A escalates cases the agent could solve. B pushes the work onto the customer. C gives no usable facts, and self-reported confidence is poorly calibrated.

**Q7: A**

The root cause is attention dilution. B: more room doesn’t improve attention. C is a vague instruction. D suppresses real bugs that appear in only one run.

**Q8: C**

An open-ended task needs dynamic decomposition. A is a fixed pipeline that ignores priority. B dilutes attention and may not fit. D pushes the discovery work back onto people.

**Q9: D**

Most context is still valid, so targeted re-analysis is cheapest and correct. A wastes work on 197 unchanged files. B copies the same stale context. C shrinks context but doesn’t fix stale facts.

**Q10: B**

The coordinator should select subagents by query complexity. A only helps repeated questions. C breaks complex queries that need reports. D speeds up waste instead of removing it.

**Q11: C**

Decomposing multi-concern requests is the intended pattern. A moves the work to the customer. B hurts first-contact resolution. D: length wasn’t the cause.

**Q12: A**

Hub-and-spoke routing gives observability and consistent error handling in one place. B scatters logs without central error handling. C can’t tell a failure from a valid empty result. D adds complexity to fix a self-made problem.

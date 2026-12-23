# Domain 4 quiz: answers

Back to [the questions](quiz-questions.md).

**Q1: B**

Explicit categories of what to report and skip improve precision and rebuild trust. A and C are vague confidence instructions that don't work. D hides real bugs behind an arbitrary limit.

**Q2: A**

Targeted examples with reasoning teach the judgment that instructions alone didn't. B and C don't add understanding. D overcorrects and hurts first-contact resolution.

**Q3: C**

`any` guarantees a tool call and lets Claude choose the right schema. A forces the wrong schema for two of three types. B allows text replies. D brings back JSON syntax errors.

**Q4: D**

Valid structure doesn't mean correct meaning; semantic checks need validation and feedback. A: the schema is doing its job. B and C misread what tool_use guarantees.

**Q5: A**

A nullable field lets Claude say "not present" honestly. B can't create real data and encourages fabrication. C loses the field when it exists. D is vague while the schema still demands a value.

**Q6: B**

Nobody is waiting, so batches give the 50% saving; refining on a sample first avoids paying for thousands of failed requests. A and D pay full price. C risks a costly mass resubmission if the prompt has problems.

**Q7: C**

The Batches API doesn't support multi-turn tool calling within one request. A, B and D describe behaviour it doesn't have.

**Q8: A**

Focused passes fix attention dilution; an integration pass catches cross-file issues. B doesn't make attention even. C suppresses real bugs found in only one run. D moves the burden to developers.

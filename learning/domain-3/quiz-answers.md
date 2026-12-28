# Domain 3 quiz: answers

Back to [the questions](quiz-questions.md).

**Q1: C**

Glob-scoped rules apply conventions by file path wherever files live, and load only when relevant. A relies on Claude inferring which section applies. B relies on manual invocation. D can't handle test files spread across many folders.

**Q2: A**

The complexity is already known: many files and architectural decisions call for planning first. B risks costly rework. C assumes the right design without exploring. D ignores the stated complexity.

**Q3: B**

An action that must happen every time needs an enforced hook. A is guidance Claude can still skip. C depends on someone remembering. D only affects reviews.

**Q4: D**

These two options cap spend and agentic turns in non-interactive runs. A controls output format, not cost. B and C are requests, not limits.

**Q5: A**

Append keeps the default system prompt and adds your focus. B replaces the defaults entirely. C only makes the run non-interactive. D shapes the output, not the instructions.

**Q6: C**

A model reviewing its own work in the same session keeps its earlier reasoning and is less likely to question it; an independent instance catches more. A and B keep the same biased context. D skips files at random relative to where bugs are.

**Q7: C**

Forking runs the skill in an isolated context and returns only its result. A is about which tools the skill uses, not output size. B only shows the expected argument. D changes who has the skill, not its output.

**Q8: B**

Concrete input/output examples communicate a transformation better than prose. A repeats what already failed. C is for designing big changes, not formatting. D only affects code review.

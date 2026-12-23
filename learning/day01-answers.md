# Day 1 (Tue Dec 22): Answers

Back to: [Day 1 questions](day01-questions.md) · [Day 1 lessons](day01-lessons.md)

## Lesson 1 answers

**Q1: C**

When the steps never change, a fixed sequence is simpler, cheaper and easier to debug. A adds complexity with no benefit. B uses a cap as the design, which is an anti-pattern you’ll meet in Lesson 3. D multiplies the complexity.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

## Lesson 2 answers

**Q1: B**

The descriptions are the root cause: Claude can’t tell the tools apart. B fixes that cheaply. A is a brittle workaround that bypasses Claude’s understanding. C is a bigger redesign than a first fix needs. D doesn’t fix vague descriptions. This matches sample question 2 in your exam guide.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

## Lesson 3 answers

**Q1: D**

The reply had text *and* a tool request; the loop stopped on the text. `stop_reason` is the reliable signal. A fights normal model behaviour and is still probabilistic. B doesn’t touch the bug. C is another unreliable text check.

**Q2: A**

A fixed cap as the main rule cuts off tasks that needed step 6 and returns a half-finished result as if it were complete. B is that anti-pattern. C parses natural language. D sounds close, but `stop_reason` is the documented signal; reading `stop_reason` directly is the answer the exam expects.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

# Day 23 (Thu Jan 21): Answers

Back to: [Day 23 questions](day23-questions.md) · [Day 23 lessons](day23-lessons.md)

## Lesson 25 answers

**Q1: B**

Specific error feedback tells Claude exactly what to correct, so format errors are fixed in one retry. A repeats the same mistake. C costs more without telling Claude what was wrong. D loses data.

**Q2: A**

When the information lives in a document you didn't provide, retrying can't produce it. B wastes calls. C invites invented values. D pushes Claude to fabricate.

**Q3: C**

Schemas stop syntax errors, not semantic ones. Comparing Claude's own sum with the stated total, plus an explicit conflict flag, catches the mismatch in code (and check `calculated_total` against the real sum of the line items, as Lesson 25 shows). A can't check arithmetic. B is unverified. D throws away the check.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

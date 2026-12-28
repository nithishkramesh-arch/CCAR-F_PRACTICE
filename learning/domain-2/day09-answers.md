# Day 9 (Fri Jan 1): Answers

Back to: [Day 9 questions](day09-questions.md) · [Day 9 lessons](day09-lessons.md)

## Lesson 11 answers

**Q1: C**

The tools overlap, so give each one a single clear job: rename and rewrite. A adds tokens without fixing the overlap. B is a bigger redesign and loses the distinction you need. D bypasses Claude's understanding and is over-engineered for a description problem.

**Q2: A**

When descriptions are good but selection still follows a keyword, a keyword-sensitive system-prompt line is the usual cause. B: model size isn't the issue when the pattern is tied to one word. C and D don't explain why one word triggers one tool.

**Q3: B**

A do-everything tool has no clear contract. Splitting gives each job a defined input and output, so Claude picks the right one and you know what comes back. A keeps the ambiguity. C, a `mode` parameter, can suit related actions on one resource, but here the three jobs have different inputs and outputs, so one tool can't have one clear contract. D is far too generic and loses all structure.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

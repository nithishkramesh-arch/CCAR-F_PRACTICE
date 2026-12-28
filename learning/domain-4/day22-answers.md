# Day 22 (Wed Jan 20): Answers

Back to: [Day 22 questions](day22-questions.md) · [Day 22 lessons](day22-lessons.md)

## Lesson 24 answers

**Q1: C**

tool_use with a JSON schema eliminates syntax errors, and with strict mode the structure is guaranteed to match the schema. A treats the symptom and costs more calls. B and D are still probabilistic.

**Q2: A**

A nullable field lets Claude answer honestly when the information is missing, so it stops inventing values. B loses the data when it does exist. C catches only some fakes, after the fact. D is a vague instruction while the schema still demands a value.

**Q3: D**

`"other"` plus a detail field keeps categories consistent while handling new types. A loses consistency. B is impossible to complete. C lets important data go missing.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

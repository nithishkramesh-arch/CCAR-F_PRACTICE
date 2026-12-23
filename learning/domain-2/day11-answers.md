# Day 11 (Tue Jan 5): Answers

Back to: [Day 11 questions](day11-questions.md) · [Day 11 lessons](day11-lessons.md)

## Lesson 13 answers

**Q1: C**

`any` guarantees a tool call while leaving Claude free to pick the matching schema. A still allows a text reply. B forces the wrong schema for receipts and contracts. D throws away the extraction you need.

**Q2: A**

Tools outside an agent's role get misused; remove them and give a small scoped tool for the common need. B is probabilistic while the tools are still there. C makes selection worse. D breaks the separation of roles.

**Q3: D**

Forcing the tool guarantees it runs first; switching back to `auto` lets Claude choose the next steps. A: list order doesn't control which tool is called. B is probabilistic. C guarantees *a* tool call, not *this* tool.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

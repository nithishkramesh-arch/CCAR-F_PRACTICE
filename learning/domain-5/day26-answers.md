# Day 26 (Tue Jan 26): Answers

Back to: [Day 26 questions](day26-questions.md) · [Day 26 lessons](day26-lessons.md)

## Lesson 28 answers

**Q1: B**

Exact transactional facts belong in a persistent block that summarisation never touches. A and C only delay the loss: every summary still risks rounding off exact values. D is still probabilistic summarisation.

**Q2: A**

Trimming keeps only what matters, so context isn't wasted. B avoids repeat calls but still stores all 45 fields. C leaves the noise in context and relies on Claude ignoring it. D summarises away detail and still keeps the noise until then.

**Q3: D**

Models handle the start and end of long inputs best; a summary up front and clear headers counter the lost-in-the-middle effect. A just moves different reports into the middle each run. B is a soft instruction that doesn't change position effects. C helps a little but still buries findings and adds a merge step without clear structure.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

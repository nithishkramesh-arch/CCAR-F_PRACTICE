# Day 13 (Thu Jan 7): Answers

Back to: [Day 13 questions](day13-questions.md) · [Day 13 lessons](day13-lessons.md)

## Lesson 15 answers

**Q1: D**

Finding files by name pattern is exactly Glob's job, and `**` covers every folder. A searches file contents and matches any file mentioning "test". B wastes huge amounts of context. C only lists one folder, not every subfolder.

**Q2: A**

Incremental exploration starts from the entry point and follows only what's relevant. B delays the problem and still wastes context. C is arbitrary and likely misses the right files. D hands the exploration back to the developer.

**Q3: C**

Edit needs unique anchor text: make it unique, or fall back to Read + Write. A repeats the same failure. B destroys the file. D gives up on a problem with a standard fix.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

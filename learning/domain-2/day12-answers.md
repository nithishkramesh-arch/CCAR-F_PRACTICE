# Day 12 (Wed Jan 6): Answers

Back to: [Day 12 questions](day12-questions.md) · [Day 12 lessons](day12-lessons.md)

## Lesson 14 answers

**Q1: B**

Project scope shares the server with the team through Git, and `${GITHUB_TOKEN}` keeps each person's secret out of the repo. A isn't shared and stores tokens in plain text. C commits a secret. D: CLAUDE.md holds instructions; it doesn't configure servers.

**Q2: C**

A resource gives the agent the catalogue upfront, removing the exploratory calls. A lets it waste even more calls. B floods the context with every page's full content. D is a vague instruction that doesn't give the agent the information it's looking for.

**Q3: A**

Standard integrations are best served by existing community servers; custom servers are for your own workflows. B rebuilds something that already exists. C loses the live integration. D puts a secret in a shared instructions file, which is a security problem.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

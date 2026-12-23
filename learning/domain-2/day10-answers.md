# Day 10 (Mon Jan 4): Answers

Back to: [Day 10 questions](day10-questions.md) · [Day 10 lessons](day10-lessons.md)

## Lesson 12 answers

**Q1: B**

Uniform errors hide whether a retry can help. A structured error lets the agent retry transient failures and stop on policy refusals. A is a blunt cap that also blocks useful retries. C throws away recovery from real transient failures. D doesn't change the agent's behaviour now.

**Q2: C**

Marking a failure as an empty success hides the failure, so nobody retries or tries another approach. A is exactly the anti-pattern. B caches a wrong answer. D goes to the other extreme: one failure shouldn't end the whole workflow.

**Q3: D**

It's a policy (business) refusal: retrying will never work, and the customer deserves a clear explanation. A wastes retries on something that can't succeed. B is the wrong category; the agent is allowed to try, the policy says no. C hides the refusal.

*Check yourself questions have no single answer key: send your answers in the chat for feedback.*

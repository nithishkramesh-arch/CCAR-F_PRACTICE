# CCAR-F study guide

Claude Certified Architect – Foundations, exam on **Tue Feb 9, 2027**. Study 3 hours each weekday.

**How to use it:** open today's lessons, then its questions, then check the answers. Tick the day in the tracker issue.

Every lesson follows the same steps: the idea, an analogy, a picture, new words, tiny code, exam tips. Questions and answers are in separate files so you can't see the answers while you work.

## Domain 1: Agentic Architecture & Orchestration (27%)

Folder: [domain-1](domain-1/)

| Day | Date | Lessons | Questions | Answers |
| --- | --- | --- | --- | --- |
| 1 | Tue Dec 22 | [L1: What an agent loop is<br>L2: How Claude asks for a tool<br>L3: The full loop](domain-1/day01-lessons.md) | [Questions](domain-1/day01-questions.md) | [Answers](domain-1/day01-answers.md) |
| 2 | Wed Dec 23 | [L4: One coordinator, many helper agents](domain-1/day02-lessons.md) | [Questions](domain-1/day02-questions.md) | [Answers](domain-1/day02-answers.md) |
| 3 | Thu Dec 24 | [L5: Briefing helper agents](domain-1/day03-lessons.md) | [Questions](domain-1/day03-questions.md) | [Answers](domain-1/day03-answers.md) |
| 4 | Fri Dec 25 | [L6: Rules that must never break<br>L7: Several problems at once, and handing over to a human](domain-1/day04-lessons.md) | [Questions](domain-1/day04-questions.md) | [Answers](domain-1/day04-answers.md) |
| 5 | Mon Dec 28 | [L8: Hooks, code that runs at fixed moments](domain-1/day05-lessons.md) | [Questions](domain-1/day05-questions.md) | [Answers](domain-1/day05-answers.md) |
| 6 | Tue Dec 29 | [L9: Fixed steps vs adaptive steps<br>L10: Pausing, resuming and forking sessions](domain-1/day06-lessons.md) | [Questions](domain-1/day06-questions.md) | [Answers](domain-1/day06-answers.md) |
| 7 | Wed Dec 30 | [Exercise 1: support agent with escalation](domain-1/exercise-1.md) | | |
| 8 | Thu Dec 31 | Domain 1 quiz (12 questions) | [Quiz](domain-1/quiz-questions.md) | [Answers](domain-1/quiz-answers.md) |

**Revision:** [Domain 1 revision notes](domain-1/revision-notes.md), a dense summary of Lessons 1–10 for daily revision.

## Domain 2: Tool Design & MCP Integration (18%)

Folder: [domain-2](domain-2/)

| Day | Date | Lessons | Questions | Answers |
| --- | --- | --- | --- | --- |
| 9 | Fri Jan 1 | [L11: Writing tool descriptions Claude can't misread](domain-2/day09-lessons.md) | [Questions](domain-2/day09-questions.md) | [Answers](domain-2/day09-answers.md) |
| 10 | Mon Jan 4 | [L12: Tool errors that tell Claude what to do next](domain-2/day10-lessons.md) | [Questions](domain-2/day10-questions.md) | [Answers](domain-2/day10-answers.md) |
| 11 | Tue Jan 5 | [L13: Which agent gets which tools, and tool_choice](domain-2/day11-lessons.md) | [Questions](domain-2/day11-questions.md) | [Answers](domain-2/day11-answers.md) |
| 12 | Wed Jan 6 | [L14: Connecting MCP servers to Claude Code and agents](domain-2/day12-lessons.md) | [Questions](domain-2/day12-questions.md) | [Answers](domain-2/day12-answers.md) |
| 13 | Thu Jan 7 | [L15: The built-in tools: Read, Write, Edit, Bash, Grep, Glob](domain-2/day13-lessons.md) | [Questions](domain-2/day13-questions.md) | [Answers](domain-2/day13-answers.md) |
| 13 | Thu Jan 7 | [Exercise 2b: tool design lab](domain-2/exercise-2b-tools.md) | | |
| | | Domain 2 quiz | [Quiz](domain-2/quiz-questions.md) | [Answers](domain-2/quiz-answers.md) |

**Revision:** [Domain 2 revision notes](domain-2/revision-notes.md).

## Domain 3: Claude Code Configuration & Workflows (20%)

Folder: [domain-3](domain-3/)

| Day | Date | Lessons | Questions | Answers |
| --- | --- | --- | --- | --- |
| 14 | Fri Jan 8 | [L16: CLAUDE.md: who gets which instructions](domain-3/day14-lessons.md) | [Questions](domain-3/day14-questions.md) | [Answers](domain-3/day14-answers.md) |
| 15 | Mon Jan 11 | [L17: Slash commands and skills](domain-3/day15-lessons.md) | [Questions](domain-3/day15-questions.md) | [Answers](domain-3/day15-answers.md) |
| 16 | Tue Jan 12 | [L18: Rules that load only for matching files<br>L19: Plan mode vs direct execution](domain-3/day16-lessons.md) | [Questions](domain-3/day16-questions.md) | [Answers](domain-3/day16-answers.md) |
| 17 | Wed Jan 13 | [L20: Getting better results step by step](domain-3/day17-lessons.md) | [Questions](domain-3/day17-questions.md) | [Answers](domain-3/day17-answers.md) |
| 18 | Thu Jan 14 | [L21: Claude Code in CI/CD pipelines](domain-3/day18-lessons.md) | [Questions](domain-3/day18-questions.md) | [Answers](domain-3/day18-answers.md) |
| 19 | Fri Jan 15 | [Exercise 2: Claude Code set up for a team](domain-3/exercise-2.md) | | |
| | | Domain 3 quiz | [Quiz](domain-3/quiz-questions.md) | [Answers](domain-3/quiz-answers.md) |

**Revision:** [Domain 3 revision notes](domain-3/revision-notes.md).

## Domain 4: Prompt Engineering & Structured Output (20%)

Folder: [domain-4](domain-4/)

| Day | Date | Lessons | Questions | Answers |
| --- | --- | --- | --- | --- |
| 20 | Mon Jan 18 | [L22: Explicit criteria, fewer false alarms](domain-4/day20-lessons.md) | [Questions](domain-4/day20-questions.md) | [Answers](domain-4/day20-answers.md) |
| 21 | Tue Jan 19 | [L23: Few-shot examples](domain-4/day21-lessons.md) | [Questions](domain-4/day21-questions.md) | [Answers](domain-4/day21-answers.md) |
| 22 | Wed Jan 20 | [L24: Structured output with tool_use and JSON schemas](domain-4/day22-lessons.md) | [Questions](domain-4/day22-questions.md) | [Answers](domain-4/day22-answers.md) |
| 23 | Thu Jan 21 | [L25: Validate, retry with feedback, and know when retrying is pointless](domain-4/day23-lessons.md) | [Questions](domain-4/day23-questions.md) | [Answers](domain-4/day23-answers.md) |
| 24 | Fri Jan 22 | [L26: The Message Batches API<br>L27: Independent reviewers and multi-pass review](domain-4/day24-lessons.md) | [Questions](domain-4/day24-questions.md) | [Answers](domain-4/day24-answers.md) |
| 25 | Mon Jan 25 | [Exercise 3: structured data extraction pipeline](domain-4/exercise-3.md) | | |
| | | Domain 4 quiz | [Quiz](domain-4/quiz-questions.md) | [Answers](domain-4/quiz-answers.md) |

**Revision:** [Domain 4 revision notes](domain-4/revision-notes.md).

## Domain 5: Context Management & Reliability (15%)

Folder: [domain-5](domain-5/)

| Day | Date | Lessons | Questions | Answers |
| --- | --- | --- | --- | --- |
| 26 | Tue Jan 26 | [L28: Keeping key facts safe in long conversations](domain-5/day26-lessons.md) | [Questions](domain-5/day26-questions.md) | [Answers](domain-5/day26-answers.md) |
| 27 | Wed Jan 27 | [L29: When to escalate, and what to do when it's unclear](domain-5/day27-lessons.md) | [Questions](domain-5/day27-questions.md) | [Answers](domain-5/day27-answers.md) |
| 28 | Thu Jan 28 | [L30: Passing errors up through a multi-agent system<br>L31: Context in big codebases and long sessions](domain-5/day28-lessons.md) | [Questions](domain-5/day28-questions.md) | [Answers](domain-5/day28-answers.md) |
| 29 | Fri Jan 29 | [L32: Human review and trustworthy confidence<br>L33: Keeping track of where every fact came from](domain-5/day29-lessons.md) | [Questions](domain-5/day29-questions.md) | [Answers](domain-5/day29-answers.md) |
| 30 | Mon Feb 1 | [Exercise 4: multi-agent research pipeline](domain-5/exercise-4.md) | | |
| | | Domain 5 quiz | [Quiz](domain-5/quiz-questions.md) | [Answers](domain-5/quiz-answers.md) |

**Revision:** [Domain 5 revision notes](domain-5/revision-notes.md).

## Mock exams

Two full 60-question, 120-minute mocks for Feb 2 and Feb 5, covering all 6 exam scenarios. **Don't open them before their dates.** See [mock-exams](mock-exams/README.md).

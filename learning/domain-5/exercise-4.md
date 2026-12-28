# Exercise 4: multi-agent research pipeline

Day 30 (Mon Feb 1). Build it in your `exercise-4-research` folder. It brings together Lessons 4, 5, 12, 28, 30 and 33, and matches exam Scenario 3.

**Goal:** a coordinator that sends research to helper agents, survives a helper failing, keeps every source, and handles conflicting data honestly.

## Steps

1. **Coordinator and helpers (Lessons 4–5).** Using the Agent SDK, build a coordinator with the subagent tool in its allowed tools (`"Task"` in the exam guide; it appears as `"Agent"` in the current SDK, so pre-approve both) and at least two helpers (web search, document analysis), each with only its own tools. Pass findings to each helper **in its prompt**: helpers don't inherit the coordinator's conversation or system prompt.
2. **Parallel helpers (Lesson 5).** Make the coordinator start independent helpers in **one** response. Time a run in parallel and one forced to run one after another; note the difference.
3. **Structured findings (Lesson 33).** Every helper returns JSON findings: claim, excerpt, source, date, method. Check the synthesis keeps every source.
4. **Simulated failure (Lessons 12 and 30).** Make the search helper fail on purpose (raise a timeout for one subtopic). It should retry once, then return structured error context: failure type, query tried, partial results, alternatives. The final report must mark that subtopic's coverage gap.
5. **Conflicting data (Lesson 33).** Feed two fake sources that disagree on a number (with different dates and methods). Check the report shows both values with sources, in a "contested" section, and doesn't pick one.
6. **Context discipline (Lesson 28).** Put a key-findings summary at the top of the synthesiser's input, with each helper's report under its own header.

## Done when

- [ ] One run shows helpers working in parallel.
- [ ] A forced failure produces a report with a clearly marked gap, not a crash or a silent hole.
- [ ] Conflicting numbers appear side by side with sources and dates.
- [ ] You can draw the architecture from memory and explain each arrow.

Cost tip: use the smallest model, keep topics small (2–3 subtopics), and set `max_tokens` low.

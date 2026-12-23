# Day 2 (Wed Dec 23): Questions

Answer in your own words in `notes/`, then check: [Day 2 answers](day02-answers.md). Don't open the answers until you've written yours.

## Lesson 4 questions

*Lesson 4: One coordinator, many helper agents*

### Check yourself

In `notes/lesson4.md`, in your own words:

1. Name the four jobs of a coordinator.
    the coordinator splits the task, routes the task and assign the task to each helper and once helpers shares the result, it combines the result and work on the final requirement

2. Why does a helper not know what another helper found?
    because the purpose of helper is to work on the task assigned by coordinator and since coordinator takes care of combining and giving the final result, the helper dont need to worry about other helpers result or work it did, the idea is to split and work

3. A report misses a whole area of the topic, but every helper did its job well. Where is the bug?
    the bug is under the coordinator, even though helpers shares the result, the coordinator need to use the combined result, the bug can be either clubbing the results from helper or coordinator itself forgets to include to generate the final report

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A research system on “impact of AI on creative industries” produces reports covering only digital art, graphic design and photography. Logs show every helper succeeded. The coordinator split the topic into those three subtasks. What’s the root cause?

- **A.** The search helper’s queries aren’t broad enough.
- **B.** The synthesis helper doesn’t check for gaps.
- **C.** The coordinator’s decomposition is too narrow.
- **D.** The analysis helper filters out non-visual sources.

Answer - c
    Because, while splitting up the tasks, we need to be make sure that it should cover the sufficient topics.

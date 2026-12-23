# Day 3 (Thu Dec 24): Questions

Answer in your own words in `notes/`, then check: [Day 3 answers](day03-answers.md). Don't open the answers until you've written yours.

## Lesson 5 questions

*Lesson 5: Briefing helper agents*

### Check yourself

In `notes/lesson5.md`, in your own words:

1. The coordinator never starts any helper. Name the first setting you’d check.
2. Why must the researchers’ findings be pasted into the writer’s brief?
3. Why give a helper a goal and a quality bar instead of a step-by-step procedure?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A research run takes 3 times longer than expected. Logs show the coordinator starts one researcher, waits for its result, then starts the next. The three areas don’t depend on each other. What’s the fix?

- **A.** Have the coordinator issue all three Task calls in a single reply.
- **B.** Merge the three researchers into one helper with every tool.
- **C.** Run the researchers through the Message Batches API.
- **D.** Switch the coordinator to a larger model.

**Q2.** The writer’s reports have no sources, although the researchers return them. The coordinator briefs the writer with: “Write a report on AI in creative industries using the research done so far.” What’s wrong?

- **A.** The writer needs the WebSearch tool to find the sources again.
- **B.** The writer should share memory with the researchers.
- **C.** The writer’s `max_tokens` is too low to include sources.
- **D.** The brief doesn’t contain the findings; the writer can’t see the earlier research.

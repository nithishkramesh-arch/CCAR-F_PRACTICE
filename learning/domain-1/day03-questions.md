# Day 3 (Thu Dec 24): Questions

Answer in your own words in `notes/`, then check: [Day 3 answers](day03-answers.md). Don't open the answers until you've written yours.

## Lesson 5 questions

*Lesson 5: Briefing helper agents*

### Check yourself

In `notes/lesson5.md`, in your own words:

1. The coordinator never starts any helper. Name the first setting you’d check.
    we need to include allowed tools in the ClaudeAgentOptions, otherwise helpers wont get started and sometimes, if the task is simple, coordinator takes care of the helpers work.

2. Why must the researchers’ findings be pasted into the writer’s brief?
    because the writers task depends on researchers findings, even though researcher cant directly send the findings to writer, co-ordinator needs to share to writer so that writer works on the findings

3. Why give a helper a goal and a quality bar instead of a step-by-step procedure?
    because, while working on the task, we can't predict each and every steps, so defining procedure wont give us the proper result, so that we can provide a goal and the metrics for the result

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A research run takes 3 times longer than expected. Logs show the coordinator starts one researcher, waits for its result, then starts the next. The three areas don’t depend on each other. What’s the fix?

- **A.** Have the coordinator issue all three Task calls in a single reply.
- **B.** Merge the three researchers into one helper with every tool.
- **C.** Run the researchers through the Message Batches API.
- **D.** Switch the coordinator to a larger model.

Answer - 
    Option A is correct, since we know a researcher took time, we can call all other helpers at the same time which would reduce the time 

    if we merger those researchers into one helper, then we are simply calling the claude to provide the result and it wont reduce the time it took and it will overload the helper by definfing multiple task, so B is not correct

    Option C also wrong, because message batches api is for longer tasks which doesnt have any urgent or immediate results, since we need this result within a short period of time, we cant use messages batch

    Option D was also wrong, because, changing the model wont fix the time it took. Changing the model is fine when we need higher potential and high end result

**Q2.** The writer’s reports have no sources, although the researchers return them. The coordinator briefs the writer with: “Write a report on AI in creative industries using the research done so far.” What’s wrong?

- **A.** The writer needs the WebSearch tool to find the sources again.
- **B.** The writer should share memory with the researchers.
- **C.** The writer’s `max_tokens` is too low to include sources.
- **D.** The brief doesn’t contain the findings; the writer can’t see the earlier research.

    Option A is wrong, because, the purpose of writer is to work on the findings provided by researcher, if we provide websearch tool to writer, then it did the same task as researcher

    Option B is wrong, helpers dont know what other helpers are doing and helpers cant share memory with other helpers

    Option C is wrong, as we mentioned, the purpose of writer is to work on the findings provided by researcher, max_token is not the issue here

    Option D is correct, if we have not mentioned co-ordinator to share the findings to writer, then writer cant able to see the findings, so the brief should contain the findings from researcher

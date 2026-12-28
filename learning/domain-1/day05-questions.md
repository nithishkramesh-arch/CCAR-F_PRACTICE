# Day 5 (Mon Dec 28): Questions

Answer in your own words in `notes/`, then check: [Day 5 answers](day05-answers.md). Don't open the answers until you've written yours.

## Lesson 8 questions

*Lesson 8: Hooks, code that runs at fixed moments*

### Check yourself

In `notes/lesson8.md`, in your own words:

1. What’s the difference between PreToolUse and PostToolUse? Use the airport.
    the purpose of pretooluse is to validate the incoming request, to verify whether it satisfied the criteria similar to verifying the passengers who are trying to onboard to the flight, and the PostToolUse is to finalize the result by applying the standards which we define, like modifying the time stamp, similar to air hosters who helps us to arrange the seats

2. Why does the deny reason matter so much?
    because, if we have not provided the exact reason, the model might confuse with the result and tries to use the different available tools if possible, for example, if we are trying to deny the refund above 500 and not mentioned to escalte the result to human intervention, a huge possible gap will be there and the model decides to use other tool lets say cancel the refund

3. Why normalise dates in code instead of telling Claude “convert all dates before comparing”?
    because we dont know what kind of timezone the claude might decide, it might decide est or pt or ist and that will not be a standard one, we can mention to use utc but still it is in the prompt which is kind of probable guardrails, hence mentioning in posttooluse is suitable here

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Three MCP tools return dates as a Unix timestamp, an ISO string and “22/12/2026”. The agent sometimes decides an order is late when it isn’t. What’s the most reliable fix?

- **A.** A system prompt telling Claude to convert all dates before comparing.
- **B.** A new `convert_date` tool that Claude can call when it notices a date.
- **C.** A PostToolUse hook that converts every date to one format before Claude sees it.
- **D.** Few-shot examples of correct date conversions.

    Option A is wrong, because mentionining in prompt is probabilistic and some times, it might hit and some times, it might ignore 
    Option B is wrong, this is a fine approach but still, if the end result doesnt mentions about using the tool at the end, the tool might not be used and it will get missed
    Option C is correct, it will apply at end of all responses similar to finalize block
    option D is wront, it is same as Option A as probabilistic

**Q2.** Policy says refunds over $500 need a human. Refunds above that still slip through in about 2% of cases, despite a clear system prompt. What’s the fix?

- **A.** A PreToolUse hook on `process_refund` that denies amounts over $500 and tells the agent to escalate.
- **B.** Put the rule at the start and the end of the system prompt.
- **C.** A nightly job that reverses refunds over $500.
- **D.** A PostToolUse hook that warns the agent after a large refund.

    Option A is correct, because if we have defined the hook at the start of the request, before even processing, the model could understand the guardrail and avoid proceeding if the hook got fails
    Option B is wrong, it is probabilistic
    Option C is wrong, this is a additional task which we are aware of the end result, 
    Option D is wrong, the action should take before processing the request.

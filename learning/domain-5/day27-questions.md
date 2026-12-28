# Day 27 (Wed Jan 27): Questions

Answer in your own words in `notes/`, then check: [Day 27 answers](day27-answers.md). Don't open the answers until you've written yours.

## Lesson 29 questions

*Lesson 29: When to escalate, and what to do when it's unclear*

### Check yourself

In `notes/lesson29.md`, in your own words:

1. Name the three valid escalation triggers.
2. Why aren't sentiment and self-reported confidence good escalation signals?
3. What should the agent do when two customers match the same name?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your agent resolves only 55% of cases on first contact (target 80%). It escalates simple damage replacements that come with photo evidence, but tries to handle policy-exception requests itself. What's the most effective fix?

- **A.** Have the agent rate its confidence 1–10 and escalate below 6.
- **B.** Add sentiment analysis and escalate angry customers.
- **C.** Add explicit escalation criteria with few-shot examples to the system prompt.
- **D.** Train a separate classifier on past tickets.

**Q2.** A customer opens with: "I don't want a bot. Put me through to a person." What should the agent do?

- **A.** Escalate immediately.
- **B.** Look up the account first, so the human receives a fully diagnosed case.
- **C.** Offer one attempt to resolve it, and escalate if the customer declines again.
- **D.** Escalate only after collecting the order number, which the human will need.

**Q3.** `get_customer("Priya")` returns three customers. What should the agent do?

- **A.** Pick the one with the most recent order.
- **B.** Ask the customer for another identifier, such as an email or order number.
- **C.** Escalate, because identity mistakes are too risky for the agent to resolve.
- **D.** Pick the account whose city matches the customer's IP address.

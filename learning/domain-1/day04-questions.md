# Day 4 (Fri Dec 25): Questions

Answer in your own words in `notes/`, then check: [Day 4 answers](day04-answers.md). Don't open the answers until you've written yours.

## Lesson 6 questions

*Lesson 6: Rules that must never break*

### Check yourself

In `notes/lesson6.md`, in your own words:

1. Why isn’t “Always verify the customer first” in the system prompt enough for refunds?
2. When the gate blocks a call, why does it return an error message instead of crashing?
3. Name one rule that’s fine as a prompt instruction, and one that needs a gate.

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** In 8% of conversations, your agent calls `process_refund` before `get_customer`, sometimes refunding the wrong account. The system prompt already says verification is required. What’s the most effective fix?

- **A.** Rewrite the instruction in capitals and repeat it at the end of the system prompt.
- **B.** Block `process_refund` in code until `get_customer` has returned a verified customer ID.
- **C.** Add few-shot examples of the agent verifying customers first.
- **D.** Add a classifier that turns off refund tools for requests that don’t mention refunds.

## Lesson 7 questions

*Lesson 7: Several problems at once, and handing over to a human*

### Check yourself

In `notes/lesson7.md`, in your own words:

1. Why verify the customer once instead of once per issue?
2. What happens when an escalation just says “Customer is upset, please help”?
3. Why is making the fields **required** in the schema better than asking for them in the prompt?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Human agents say escalated cases arrive with only “Needs help with refund”. They spend minutes re-asking customers for details. What’s the best fix?

- **A.** Escalate earlier, so less information is lost.
- **B.** Make escalations include a structured summary: customer ID, issue, root cause, amount, actions taken, recommended action.
- **C.** Ask the customer to repeat everything when the human joins.
- **D.** Include the agent’s confidence score with each escalation.

**Q2.** A customer writes about a damaged item and a wrong delivery address on a second order. The agent replaces the item and never mentions the address. What should change?

- **A.** Escalate every message that contains more than one issue.
- **B.** Ask customers to send one message per issue.
- **C.** Increase `max_tokens` so the reply has room for both.
- **D.** Instruct the agent to identify every separate issue, investigate each, and resolve all of them in one reply.

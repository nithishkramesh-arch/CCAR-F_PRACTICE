# Day 4 (Fri Dec 25): Questions

Answer in your own words in `notes/`, then check: [Day 4 answers](day04-answers.md). Don't open the answers until you've written yours.

## Lesson 6 questions

*Lesson 6: Rules that must never break*

### Check yourself

In `notes/lesson6.md`, in your own words:

1. Why isn’t “Always verify the customer first” in the system prompt enough for refunds?
    because sometimes, the prompt might get ignored and if the validation is soft validation, we can go with prompt, but if a validation is stricter we can go with code validation
2. When the gate blocks a call, why does it return an error message instead of crashing?
    thats what we have designed but at the same time, throwing error breaks the flow and the user needs to start from scratch, instead of that we can ask the explain the issue to claude that the user is not authenticated and we can retry by authenticating the user
3. Name one rule that’s fine as a prompt instruction, and one that needs a gate.
    if the rule is a soft validation, we can fo with prompt instruction, if it needs a sticter validation, basically authenticating before sharing the result, we need to go with gate

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** In 8% of conversations, your agent calls `process_refund` before `get_customer`, sometimes refunding the wrong account. The system prompt already says verification is required. What’s the most effective fix?

- **A.** Rewrite the instruction in capitals and repeat it at the end of the system prompt.
- **B.** Block `process_refund` in code until `get_customer` has returned a verified customer ID.
- **C.** Add few-shot examples of the agent verifying customers first.
- **D.** Add a classifier that turns off refund tools for requests that don’t mention refunds.

    option A is wrong, because even though we changed the tone of the prompt, still it is a prompt validation and that wont change the result
    Option B is correct, because for this particular scenario, a code validation ie we need to implement the gate so that we can avoid such scenarios
    Option C is wrong, it is same as option a, as this is a prompt validation
    Option D is wrong, for this particular scenario, we need to implement the gate, so that all transactions will get validated and then refund functionality will run
## Lesson 7 questions

*Lesson 7: Several problems at once, and handing over to a human*

### Check yourself

In `notes/lesson7.md`, in your own words:

1. Why verify the customer once instead of once per issue?
    so that, if a customer asks multiple requirements in the same question, we can disect and use the same verification to answer those questions
2. What happens when an escalation just says “Customer is upset, please help”?
    we can divert the request to human, since the escalation doesnt address any issues
3. Why is making the fields **required** in the schema better than asking for them in the prompt?
    because, user might not aware of the parameter terms we are using and defining in the prompt might get ignored

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Human agents say escalated cases arrive with only “Needs help with refund”. They spend minutes re-asking customers for details. What’s the best fix?

- **A.** Escalate earlier, so less information is lost.
- **B.** Make escalations include a structured summary: customer ID, issue, root cause, amount, actions taken, recommended action.
- **C.** Ask the customer to repeat everything when the human joins.
- **D.** Include the agent’s confidence score with each escalation.

    option A is wrong, because without any reason we are escalating to human which reduces the involment of claude, also it contains less information in the summary which makes the human to ask additional details to user
    option B is correct, because while escalating, instead of asking the same inputs from the user, we need structured summary
    option C is wrong, this breaks the purpose
    Option D is wrong, agents confidence wont contribute any infos to the summary of the conversation


**Q2.** A customer writes about a damaged item and a wrong delivery address on a second order. The agent replaces the item and never mentions the address. What should change?

- **A.** Escalate every message that contains more than one issue.
- **B.** Ask customers to send one message per issue.
- **C.** Increase `max_tokens` so the reply has room for both.
- **D.** Instruct the agent to identify every separate issue, investigate each, and resolve all of them in one reply.

    Option A is wrong, because escalating wont solve this issue, seggregating the issue into multiple queries solves the issue
    Option B is wrong, we cant ask customers to convey one issue per message and that is not the right approach to do
    Option C is wrong, increasing the token wont resolve this type of issue
    Option D is correct, we need to segregate the issue into multiple, investigate and resolve them in one reply

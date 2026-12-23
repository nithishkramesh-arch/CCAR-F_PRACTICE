# Exercise 1: support agent with escalation

Day 7 (Wed Dec 30) is for finishing this. Build it step by step alongside Lessons 1–10, in your `exercise-1-support-agent` folder.

Build this over weeks 1 and 2: it is the guide’s Exercise 1 and matches exam Scenario 1. Use mock data in Python dictionaries; you don’t need a real backend.

```mermaid
flowchart LR
    C["Customer message"] --> L["Agent loop<br/>Claude + stop_reason"]
    L --> H["Hooks<br/>PreToolUse: gate<br/>PostToolUse: normalise"]
    H --> M["MCP server<br/>get_customer, lookup_order,<br/>process_refund, escalate_to_human"]
    H -- "refund over $500<br/>or unverified" --> E["Escalate to human<br/>with hand-off summary"]
    M -- "tool results, normalised,<br/>back to Claude" --> L
```

Every tool call from the loop passes the hooks first: an unverified or over-limit refund is turned into an escalation, and results come back normalised.

**Build steps:**

1. **Step 1 (1.1):** Write the agentic loop from Lesson 3 with two fake tools. Print `stop_reason` on every turn so you see the loop working.
2. **Step 2 (1.1):** Break it on purpose: stop on text instead of `stop_reason`, and watch it end early. Write down what happened.
3. **Step 3 (1.4):** Add the four tools from the diagram as an MCP server. Give `get_customer` and `lookup_order` detailed descriptions that say when to use each.
4. **Step 4 (1.4):** Add the verification gate. Test a message that gives only an order number and confirm the gate blocks it.
5. **Step 5 (1.5):** Add the `PreToolUse` hook that blocks refunds over $500 and redirects to `escalate_to_human`.
6. **Step 6 (1.5):** Make the three tools return dates in different formats. Add the `PostToolUse` normaliser.
7. **Step 7 (1.4):** Make `escalate_to_human` require the structured hand-off summary from Lesson 7.
8. **Step 8 (1.4):** Test the multi-issue message: “My order 77120 is late and I was charged twice.” Check both issues get resolved.
9. **Step 9 (1.2, 1.3):** Add a coordinator that sends billing questions to a billing subagent and order questions to an orders subagent, passing the verified customer details in each prompt.
10. **Step 10:** Draw your final architecture by hand, compare it with the diagram above, and explain every difference.

**Cost tip:** use the smallest current model while building, keep `max_tokens` low, and set a spending limit in the Claude Console. These test runs should cost very little.

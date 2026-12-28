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

**Two tracks.** Steps 1–4 use the hand-written Messages API loop (Lessons 3, 6, 7, 12), where a "hook" is simply your own code in the loop. Steps 5–10 use the Agent SDK, where the SDK runs the loop and hooks are registered with `HookMatcher`. Build Steps 1–4 first, then rebuild the agent once in the SDK for Steps 5–10, using [lesson08_hooks_sdk.py](code/lesson08_hooks_sdk.py) and [lesson08_normalise_sdk.py](code/lesson08_normalise_sdk.py) as templates.

**Build steps:**

1. **Step 1 (1.1):** Write the agentic loop from Lesson 3 with two fake tools. Print `stop_reason` on every turn so you see the loop working. *(Template: [lesson03_full_loop.py](code/lesson03_full_loop.py).)*
2. **Step 2 (1.1):** Break it on purpose: stop on text instead of `stop_reason`, and watch it end early. Write down what happened.
3. **Step 3 (2.2):** Add **structured error responses**: every tool failure returns `errorCategory` (transient, validation, permission), `isRetryable` and a readable message, with `is_error` set on the tool result. *(Lesson 12, [lesson12_structured_errors.py](../domain-2/code/lesson12_structured_errors.py).)*
4. **Step 4 (1.4):** Add the verification gate. Test a message that gives only an order number and confirm the gate blocks it. *(Template: [lesson06_gate.py](code/lesson06_gate.py).)*
5. **Step 5 (1.4, 2.4):** Move to the Agent SDK: define the four tools from the diagram with `@tool` and `create_sdk_mcp_server`, with detailed descriptions for `get_customer` and `lookup_order`. *(Template: [lesson08_hooks_sdk.py](code/lesson08_hooks_sdk.py).)*
6. **Step 6 (1.5):** Add the `PreToolUse` hook that blocks refunds over $500 and redirects to `escalate_to_human`.
7. **Step 7 (1.5):** Make the tools return dates in different formats, and add the `PostToolUse` normaliser that returns `updatedToolOutput`. *(Template: [lesson08_normalise_sdk.py](code/lesson08_normalise_sdk.py).)*
8. **Step 8 (1.4):** Make `escalate_to_human` require the structured hand-off summary from Lesson 7. In the SDK, `@tool` has no `strict` option, so enforce it inside the tool: validate the input (for example with a Pydantic model) and, if fields are missing, return `is_error: True` with a message naming them. (`"strict": True` is the Messages API way to do the same thing, as in Lesson 7.)
9. **Step 9 (1.4):** Test the multi-issue message: “My order 77120 is late and I was charged twice.” Check both issues get resolved.
10. **Step 10 (1.2, 1.3):** Add a coordinator that sends billing questions to a billing subagent and order questions to an orders subagent, passing the verified customer details in each prompt.
11. **Step 11:** Draw your final architecture by hand, compare it with the diagram above, and explain every difference.

**Cost tip:** use the smallest current model while building, keep `max_tokens` low, and set a spending limit in the Claude Console. These test runs should cost very little.

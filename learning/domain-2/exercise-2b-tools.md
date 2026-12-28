# Exercise 2b: tool design lab

Day 13 (Thu Jan 7), after Lesson 15 and before the Domain 2 quiz. About 1–2 hours. Build it in `exercise-1-support-agent/tool_lab/`. It practises Lessons 11–13 hands-on, because Domain 2 is 18% of the exam.

**Goal:** see with your own eyes how descriptions, error design and `tool_choice` change Claude's behaviour, and record the evidence.

## Part 1: vague vs clear descriptions (Lesson 11)

1. Create three tools with **deliberately vague, overlapping** descriptions: `get_customer` ("Gets customer info"), `lookup_order` ("Gets order info") and `search_records` ("Searches records").
2. Write 10 test messages, e.g. "Where's order 77120?", "I'm priya@example.com, check my account", "Find everything about my last purchase".
3. Run all 10 and **log which tool Claude picks** for each. Count the wrong picks.
4. Rewrite the three descriptions with purpose, input format, an example and a boundary ("use X instead for..."). Run the same 10 again and count again.
5. Bonus: add a system-prompt line "For any search, use search_records" and watch it override your good descriptions (keyword sensitivity).

Write in `notes/tool_lab.md`: wrong picks before, wrong picks after, and the one change that helped most.

## Part 2: structured errors (Lesson 12)

1. Make `process_refund` fail in four ways: a timeout (transient), a bad order ID (validation), outside the 30-day window (business) and an unauthorised user (permission).
2. **Version A:** every failure returns `{"error": "Operation failed"}`. Run each case and watch what Claude does: does it retry a policy refusal?
3. **Version B:** return `errorCategory`, `isRetryable` and a message in the content, with `is_error` set on the tool result, (plus a customer-friendly message for the business case). Run the same four cases.
4. Add `search_orders` returning `{"orders": [], "count": 0}` for an email with no orders, and confirm Claude treats it as "nothing found", not as a failure.

Record, for each case, what Claude did in Version A and in Version B.

## Part 3: tool_choice (Lesson 13)

1. Define two extraction tools, `extract_invoice` and `extract_receipt`.
2. Send a receipt with `tool_choice` `auto`. Does Claude ever reply in plain text?
3. Repeat with `any`. Confirm it always calls a tool, and picks the receipt tool.
4. Repeat with forced `{"type": "tool", "name": "extract_invoice"}`. See it use the wrong schema for a receipt, and note why forcing is only right when you know which tool must run.

## Done when

- [ ] You have before-and-after numbers for Part 1.
- [ ] You can show the difference generic and structured errors made in Part 2.
- [ ] You can explain from your own results when to use `auto`, `any` and forced.

Cost tip: 10 short messages × 2 runs, plus a few error cases on the smallest model, costs well under a cent.

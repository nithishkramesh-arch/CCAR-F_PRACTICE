# Day 1 (Tue Dec 22): Questions

Answer in your own words in `notes/`, then check: [Day 1 answers](day01-answers.md). Don't open the answers until you've written yours.

## Lesson 1 questions

*Lesson 1: What an agent loop is*

### Check yourself

Answer in your own words in `notes/lesson1.md`, without looking back:

1. Why can’t Claude look up an order by itself?
2. What does your code do when `stop_reason` is `tool_use`? And when it’s `end_turn`?
3. Why did your first test today show `max_tokens`?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** A support task always needs the same three steps in the same order, with no decisions in between. A colleague wants to build it as an agent “because agents are more advanced”. What’s the best response?

- **A.** Build it as an agent so it can handle surprises.
- **B.** Build it as an agent with a 3-iteration cap.
- **C.** Build it as a fixed sequence, since the steps never depend on what’s found.
- **D.** Build three agents, one per step.

## Lesson 2 questions

*Lesson 2: How Claude asks for a tool*

### Check yourself

In `notes/lesson2.md`, in your own words:

1. Claude never sees your `lookup_order` Python code. So how does it decide to use that tool?
2. What is `tool_use_id` for? Use the order-slip analogy.
3. Why must Claude’s own reply be added to `messages` before the tool result?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Claude keeps calling `get_customer` when users ask “Where is my order #12345?” The two tools’ descriptions are “Retrieves customer information” and “Retrieves order details”. What’s the most effective first fix?

- **A.** Add a keyword filter in your code that forces `lookup_order` whenever a message contains “order”.
- **B.** Expand both descriptions: what each returns, input formats, example questions, and when to use one rather than the other.
- **C.** Merge both into one `lookup_anything` tool.
- **D.** Switch to a larger model.

## Lesson 3 questions

*Lesson 3: The full loop*

### Check yourself

In `notes/lesson3.md`, in your own words:

1. Who decides when the loop ends, your code or Claude? How does your code find out?
2. Claude asks for two tools in one reply. What does your code do?
3. Why does the safety cap raise an error instead of returning an answer?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your agent sometimes ends with “Let me check that order for you” and never gives the status. The loop ends with `if any(b.type == "text" for b in response.content): return`. What’s the fix?

- **A.** Tell Claude in the system prompt never to write text before calling tools.
- **B.** Raise the safety cap to 20.
- **C.** Return only when the text is longer than 100 characters.
- **D.** Keep looping while `stop_reason` is `tool_use`; return only on `end_turn`.

**Q2.** A team proposes “stop the agent after exactly 5 iterations” as their main termination rule, to control cost. What’s the best response?

- **A.** Stop on `end_turn`, and keep a higher cap only as a backstop that raises an error.
- **B.** Accept: 5 iterations is enough for most tasks.
- **C.** Stop when Claude’s reply says “task complete”.
- **D.** Stop when the reply has no tool calls in it.

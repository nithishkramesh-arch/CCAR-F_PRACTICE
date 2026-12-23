# Day 26 (Tue Jan 26): Questions

Answer in your own words in `notes/`, then check: [Day 26 answers](day26-answers.md). Don't open the answers until you've written yours.

## Lesson 28 questions

*Lesson 28: Keeping key facts safe in long conversations*

### Check yourself

In `notes/lesson28.md`, in your own words:

1. What kinds of detail does progressive summarisation lose?
2. What is "lost in the middle", and how do you design around it?
3. Why trim tool results before adding them to history?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** In long support conversations, the agent summarises older turns to save space. Customers complain it forgot the exact refund amount and the date it promised. What's the best fix?

- **A.** Summarise less often.
- **B.** Keep a structured "case facts" block (amounts, dates, order IDs, promises) outside the summary and include it every turn.
- **C.** Use a model with a bigger context window.
- **D.** Ask customers to repeat key details.

**Q2.** Each `lookup_order` call returns 45 fields, and after a few lookups the context is full of irrelevant data. What should you do?

- **A.** Trim each result to the fields relevant to the task before adding it to the conversation.
- **B.** Call `lookup_order` less often.
- **C.** Add a note asking Claude to ignore irrelevant fields.
- **D.** Start a new conversation after every lookup.

**Q3.** A synthesiser receives 8 long subagent reports and keeps ignoring the findings in reports 3 to 6. What's the best change?

- **A.** Send the reports in random order.
- **B.** Ask the synthesiser to read carefully.
- **C.** Remove reports 3 to 6.
- **D.** Put a key-findings summary at the start and organise each report under explicit headers.

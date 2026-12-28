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

- **A.** Summarise only every 20 turns instead of every 5, so fewer summaries are made and less detail is lost overall.
- **B.** Keep a structured "case facts" block (amounts, dates, order IDs, promises) outside the summary and include it every turn.
- **C.** Switch to a model with a bigger context window, so summarisation is needed far less often in long cases.
- **D.** Add "keep all amounts and dates exact" to the summariser's prompt, with an example summary that does so.

**Q2.** Each `lookup_order` call returns 45 fields, and after a few lookups the context is full of irrelevant data. What should you do?

- **A.** Trim each result to the fields relevant to the task before adding it to the conversation.
- **B.** Cache `lookup_order` results so each order is only fetched once per conversation.
- **C.** Add a system-prompt note listing the 5 fields that matter and asking Claude to ignore the rest.
- **D.** Summarise the conversation automatically every time the context passes half full.

**Q3.** A synthesiser receives 8 long subagent reports and keeps ignoring the findings in reports 3 to 6. What's the best change?

- **A.** Shuffle the reports on every run, so no report stays stuck in the middle position.
- **B.** Add "give every report equal weight" to the synthesiser's prompt, in bold, at the end.
- **C.** Split the job: synthesise reports 1–4 and 5–8 separately, then combine the two summaries.
- **D.** Put a key-findings summary at the start and organise each report under explicit headers.

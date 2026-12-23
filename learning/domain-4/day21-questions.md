# Day 21 (Tue Jan 19): Questions

Answer in your own words in `notes/`, then check: [Day 21 answers](day21-answers.md). Don't open the answers until you've written yours.

## Lesson 23 questions

*Lesson 23: Few-shot examples*

### Check yourself

In `notes/lesson23.md`, in your own words:

1. Why should a few-shot example include "why not" the alternative?
2. How do examples help Claude with cases it has never seen?
3. How can few-shot examples reduce made-up values in extraction?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your review output format varies every run (sometimes a table, sometimes bullets, missing severities), despite a detailed format description. What's the most effective fix?

- **A.** Make the format description longer.
- **B.** Add 2–3 examples showing the exact output: location, issue, severity, suggested fix.
- **C.** Lower `max_tokens`.
- **D.** Ask Claude to double-check its format.

**Q2.** An extraction pipeline often returns empty `authors` for papers that use a numbered bibliography, though it works for inline citations. What should you add?

- **A.** Few-shot examples showing correct extraction from both inline citations and numbered bibliographies.
- **B.** A rule saying "authors is required".
- **C.** A retry loop that repeats until authors isn't empty.
- **D.** A larger context window.

**Q3.** Your reviewer flags a caching pattern the team deliberately uses everywhere. What helps most?

- **A.** Remove all caching code.
- **B.** Tell Claude to ignore caching completely.
- **C.** Raise the severity threshold.
- **D.** Add examples contrasting the team's acceptable caching pattern with a genuinely buggy one.

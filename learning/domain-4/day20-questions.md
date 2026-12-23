# Day 20 (Mon Jan 18): Questions

Answer in your own words in `notes/`, then check: [Day 20 answers](day20-answers.md). Don't open the answers until you've written yours.

## Lesson 22 questions

*Lesson 22: Explicit criteria, fewer false alarms*

### Check yourself

In `notes/lesson22.md`, in your own words:

1. Why doesn't "be conservative" reduce false positives?
2. How do false positives in one category hurt the other categories?
3. Rewrite "check that comments are accurate" as an explicit criterion.

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your automated reviewer flags many style nitpicks and a few real bugs. Developers now ignore all its comments. Which prompt change improves precision most?

- **A.** Add "only report findings you are highly confident about".
- **B.** Add "be conservative".
- **C.** List exactly which categories to report (bugs, security) and which to skip (style, local patterns).
- **D.** Ask Claude to rate its confidence and hide anything below 7.

**Q2.** The "comment accuracy" category produces mostly false positives; other categories are accurate. Developers are losing trust. What's the best short-term action?

- **A.** Temporarily disable the comment-accuracy category while you improve its criteria.
- **B.** Disable the whole reviewer.
- **C.** Keep everything as it is and ask developers to be patient.
- **D.** Switch to a larger model.

**Q3.** Two runs of the reviewer label the same issue "high" and "low". What makes severity consistent?

- **A.** Ask Claude to think harder.
- **B.** Define each severity level with concrete code examples in the prompt.
- **C.** Remove severity from the output.
- **D.** Average the severities of three runs.

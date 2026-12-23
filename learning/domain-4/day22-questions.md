# Day 22 (Wed Jan 20): Questions

Answer in your own words in `notes/`, then check: [Day 22 answers](day22-answers.md). Don't open the answers until you've written yours.

## Lesson 24 questions

*Lesson 24: Structured output with tool_use and JSON schemas*

### Check yourself

In `notes/lesson24.md`, in your own words:

1. Which kind of error does tool_use with a schema remove, and which kind can still happen?
2. Why make a field nullable instead of simply required?
3. What are the `"other"` + detail pattern and the `"unclear"` value for?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your pipeline asks Claude to "return JSON" in the prompt, and about 3% of responses fail to parse. What's the most reliable fix?

- **A.** Retry every unparseable response.
- **B.** Add "return ONLY valid JSON" in capitals.
- **C.** Define an extraction tool with the schema as its input, and read the result from the tool_use block.
- **D.** Lower the temperature.

**Q2.** Contracts often have no renewal date, but your schema makes `renewal_date` a required string. Extracted renewal dates are sometimes invented. What's the best fix?

- **A.** Make `renewal_date` nullable, and tell Claude to use `null` when the document doesn't state one.
- **B.** Remove `renewal_date` from the schema.
- **C.** Add a retry loop when the date looks suspicious.
- **D.** Ask Claude to be more honest.

**Q3.** Expense categories keep growing, and new types get forced into the wrong existing category. How should the schema change?

- **A.** Remove the enum and allow free text.
- **B.** Add every possible future category now.
- **C.** Make the category optional.
- **D.** Add `"other"` to the enum, with a separate detail field describing it.

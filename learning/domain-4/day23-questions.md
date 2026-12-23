# Day 23 (Thu Jan 21): Questions

Answer in your own words in `notes/`, then check: [Day 23 answers](day23-answers.md). Don't open the answers until you've written yours.

## Lesson 25 questions

*Lesson 25: Validate, retry with feedback, and know when retrying is pointless*

### Check yourself

In `notes/lesson25.md`, in your own words:

1. What three things go into a retry request, and why each?
2. Give one failure a retry fixes and one it can't.
3. Why extract both `calculated_total` and `stated_total`?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Extractions sometimes fail Pydantic validation because dates come out as "12/03/2026" instead of "2026-03-12". What's the best retry design?

- **A.** Retry the same request unchanged up to five times.
- **B.** Send the document, the failed extraction and the specific validation error, asking for a corrected version.
- **C.** Switch to a bigger model for every request.
- **D.** Drop the date field.

**Q2.** A purchase order references a contract number, but the payment terms exist only in that separate contract, which isn't provided. Retries never fill the `payment_terms` field. What should you conclude?

- **A.** Retries can't help: the information isn't in the source. Mark it missing, or provide the contract.
- **B.** Increase the retry limit to ten.
- **C.** Tell Claude to estimate the payment terms.
- **D.** Make `payment_terms` required.

**Q3.** Extracted invoices pass schema validation, but sometimes the line items don't add up to the total. What design catches this?

- **A.** A stricter JSON schema.
- **B.** Asking Claude to "check the maths".
- **C.** Extracting `calculated_total` alongside `stated_total`, plus a `conflict_detected` flag, then comparing them in code.
- **D.** Removing the total field.

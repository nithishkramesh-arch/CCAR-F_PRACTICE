# Exercise 3: structured data extraction pipeline

Day 25 (Mon Jan 25). Build it in a new folder, `exercise-3-extraction`. It practises Lessons 22–27 (and Lesson 32 for the last step), and matches exam Scenario 6.

**Goal:** turn messy invoices into clean, validated JSON, cheaply, and know when a human must check.

## Setup

Create 10 small fake invoices as `.txt` files in different styles: a tidy table, a chatty email, one with no date, one whose line items don't add up to its total, one with an unusual category. Never use real company or customer data.

## Steps

1. **Schema (Lesson 24).** Define an `extract_invoice` tool with required fields, nullable fields for things that may be missing, and a `category` enum with `"other"` + detail and `"unclear"`. Run it on the invoice with no date and check you get `null`, not an invented date.
2. **Validation and retry (Lesson 25).** Add a Pydantic model with a totals check (`calculated_total` vs `stated_total`, plus `conflict_detected`). On failure, retry with the document, the failed extraction and the exact error. Record which errors a retry fixed and which it couldn't.
3. **Few-shot for varied formats (Lesson 23).** Add 2–3 examples (table style, email style, missing field). Compare results before and after.
4. **Batch run (Lesson 26).** Submit all 10 through the Message Batches API with `custom_id`s. Collect results, find any failures by `custom_id` and resubmit only those. Work out how often you'd need to submit to meet a 30-hour SLA.
5. **Human review routing (Lesson 32).** Have the extraction report a confidence for each field. Send anything low-confidence or with `conflict_detected: true` to a "needs review" list. Check accuracy by invoice style: is one style much worse?

## Done when

- [ ] No invented values: missing fields come back as `null`.
- [ ] You can show one error a retry fixed and one it couldn't, and explain why.
- [ ] The batch run worked, and you resubmitted only the failures.
- [ ] You can explain why "97% accurate overall" might still hide a problem (Lesson 32).

Cost tip: 10 short invoices on the smallest model, including the batch, costs a fraction of a cent.

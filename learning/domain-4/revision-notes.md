# Domain 4 revision notes: Prompt Engineering & Structured Output (20%)

A one-page summary of Lessons 22–27 for daily revision. Tick a line only when you can explain it without looking.

## Explicit criteria (4.1)
- [ ] Specific categories of what to report and skip beat "be conservative" or "high-confidence only".
- [ ] False positives in one category erode trust in all categories.
- [ ] Define severity levels with concrete code examples.
- [ ] Temporarily disable a noisy category while improving its prompt.

## Few-shot (4.2)
- [ ] Most effective fix when detailed instructions still give inconsistent results.
- [ ] 2–4 targeted examples for ambiguous cases, with reasoning and why alternatives were rejected.
- [ ] Examples teach judgment that generalises to new cases.
- [ ] Contrast acceptable patterns with genuine issues; show varied document structures; show `null` for missing data.

## Structured output (4.3)
- [ ] tool_use + JSON schema = no syntax errors; add `"strict": true` to guarantee the input follows the schema. Neither prevents semantic errors.
- [ ] Semantic errors (wrong fields, totals) still possible.
- [ ] `auto` may return text; `any` for unknown document types; forced for a specific first step.
- [ ] Nullable fields prevent fabrication; `"other"` + detail; `"unclear"`.
- [ ] Format normalisation rules go in the prompt.

## Validation and retry (4.4)
- [ ] Retry with document + failed extraction + specific errors.
- [ ] Retries fix format and structure, not missing information.
- [ ] `calculated_total` vs `stated_total`, `conflict_detected`.
- [ ] `detected_pattern` enables false-positive analysis.

## Batches (4.5)
- [ ] 50% cheaper, up to 24 hours, no latency guarantee.
- [ ] Non-blocking work only; never pre-merge checks.
- [ ] No multi-turn tool calling inside a batch request.
- [ ] `custom_id` matches results; resubmit only failures, fixed (chunking).
- [ ] SLA maths: submission interval + 24 hours ≤ SLA.
- [ ] Refine the prompt on a sample first.

## Multi-instance review (4.6)
- [ ] Self-review in the same session is weak; use an independent instance.
- [ ] Per-file passes + integration pass for large reviews.
- [ ] Verification pass with per-finding confidence for routing.

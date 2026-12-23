# Domain 5 revision notes: Context Management & Reliability (15%)

A one-page summary of Lessons 28–33 for daily revision. Tick a line only when you can explain it without looking.

## Long conversations (5.1)
- [ ] Summaries lose numbers, dates and promises; keep a case-facts block outside the summary.
- [ ] Lost in the middle: key findings first, explicit section headers.
- [ ] Trim verbose tool outputs to relevant fields before they pile up.
- [ ] Upstream agents return structured facts, citations and metadata, not long reasoning.
- [ ] Send the full history every request; tool definitions use context too.

## Escalation (5.2)
- [ ] Triggers: explicit request for a human, policy gap or exception, no progress possible.
- [ ] Explicit request → escalate immediately. Simple issue + frustration → offer to resolve first.
- [ ] Sentiment and self-reported confidence are unreliable signals.
- [ ] Multiple matches → ask for another identifier.
- [ ] First fix: explicit criteria + few-shot examples.

## Error propagation (5.3)
- [ ] Structured error context: type, attempted query, partial results, alternatives.
- [ ] Access failure ≠ valid empty result.
- [ ] Anti-patterns: silent suppression, and terminating the whole workflow.
- [ ] Local recovery first; propagate only what can't be fixed.
- [ ] Final output marks coverage gaps.

## Large codebases (5.4)
- [ ] Context degradation: vague, inconsistent answers in long sessions.
- [ ] Scratchpad files for key findings.
- [ ] Subagents for specific investigations; summarise between phases.
- [ ] Crash recovery: state exports + manifest.
- [ ] `/compact` to condense long sessions.

## Human review (5.5)
- [ ] Aggregate accuracy can hide weak segments; check by type and field.
- [ ] Stratified random sampling of high-confidence outputs.
- [ ] Calibrate field-level confidence on labelled data.
- [ ] Route low-confidence and contradictory cases to humans.

## Provenance (5.6)
- [ ] Claim-source mappings survive every hand-off.
- [ ] Conflicts: keep both values with sources; the coordinator reconciles.
- [ ] Dates on every finding to avoid false contradictions.
- [ ] Separate well-established from contested findings.
- [ ] Tables for financial data, prose for news, lists for technical findings.

# Day 29 (Fri Jan 29): Questions

Answer in your own words in `notes/`, then check: [Day 29 answers](day29-answers.md). Don't open the answers until you've written yours.

## Lesson 32 questions

*Lesson 32: Human review and trustworthy confidence*

### Check yourself

In `notes/lesson32.md`, in your own words:

1. How can 97% overall accuracy hide a serious problem?
2. What is calibration, and why is it needed before trusting confidence scores?

### Practice questions

**Q1.** Your extraction system is 97% accurate overall, and the team wants to stop human review of high-confidence outputs. What should you do first?

- **A.** Stop review for outputs above 0.9 confidence, since 97% overall is above target.
- **B.** Measure accuracy by document type and field, and keep stratified sampling of high-confidence outputs.
- **C.** Raise the confidence threshold to 0.99 and stop reviewing everything above it.
- **D.** Review a random 5% of all outputs, so every kind of document is sampled fairly.

**Q2.** Reviewers have time for only 5% of extractions. How should you choose which ones?

- **A.** A simple random 5% of all extractions, so the sample is unbiased.
- **B.** The extractions with the most fields, since they have the most chances to go wrong.
- **C.** Low-confidence fields (thresholds calibrated on labelled data) and documents with ambiguous or contradictory sources.
- **D.** Fields where the model's self-rated confidence is below 7 out of 10.

## Lesson 33 questions

*Lesson 33: Keeping track of where every fact came from*

### Check yourself

In `notes/lesson33.md`, in your own words:

1. Why must claim-source mappings survive synthesis?
2. Why are dates required in every finding?

### Practice questions

**Q1.** Two credible sources report different market sizes for the same industry. What should the synthesis do?

- **A.** Use the figure from the more recent source, and drop the older one.
- **B.** Average the two figures, and cite both sources for the result.
- **C.** Ask the synthesis agent which source it trusts more, and use that one.
- **D.** Report both values, each with its source, and mark the topic as contested.

**Q2.** Final reports contain correct claims but no sources, although the search helpers' outputs include a URL and an excerpt for every finding. Where's the most likely fault?

- **A.** Findings are passed as prose summaries, so the claim-source mappings are lost before synthesis.
- **B.** The search helper isn't asked to return a source URL for each finding.
- **C.** The report writer's prompt doesn't say that every claim needs a citation.
- **D.** The synthesis model's context is too small to hold all of the sources.

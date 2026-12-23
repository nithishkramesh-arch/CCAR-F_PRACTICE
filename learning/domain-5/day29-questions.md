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

- **A.** Stop human review; 97% is excellent.
- **B.** Measure accuracy by document type and field, and keep stratified sampling of high-confidence outputs.
- **C.** Raise the confidence threshold to 99% and stop reviewing.
- **D.** Review only the documents customers complain about.

**Q2.** Reviewers have time for only 5% of extractions. How should you choose which ones?

- **A.** A random 5% of everything.
- **B.** The longest documents.
- **C.** Low-confidence fields (thresholds calibrated on labelled data) and documents with ambiguous or contradictory sources.
- **D.** The newest documents.

## Lesson 33 questions

*Lesson 33: Keeping track of where every fact came from*

### Check yourself

In `notes/lesson33.md`, in your own words:

1. Why must claim-source mappings survive synthesis?
2. Why are dates required in every finding?

### Practice questions

**Q1.** Two credible sources report different market sizes for the same industry. What should the synthesis do?

- **A.** Use the larger figure.
- **B.** Average the two figures.
- **C.** Drop the topic from the report.
- **D.** Report both values, each with its source, and mark the topic as contested.

**Q2.** Final reports contain correct claims but no sources, although the search helpers found them. Where's the most likely fault?

- **A.** Findings are passed as prose summaries, so the claim-source mappings are lost before synthesis.
- **B.** The search helper uses the wrong search engine.
- **C.** The report is too long.
- **D.** The synthesis model is too small.

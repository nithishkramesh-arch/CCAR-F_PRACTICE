# Day 29 (Fri Jan 29): Lessons

Questions for today: [Day 29 questions](day29-questions.md)

**Contents**

- [Lesson 32: Human review and trustworthy confidence](#lesson-32-human-review-and-trustworthy-confidence)
- [Lesson 33: Keeping track of where every fact came from](#lesson-33-keeping-track-of-where-every-fact-came-from)

## Lesson 32: Human review and trustworthy confidence

*Exam task 5.5 · Domain 5*

### 1. The idea

A high overall accuracy number can hide a part of the work that's badly wrong, so measure accuracy **by document type and by field**, keep sampling even the "confident" outputs, and send uncertain cases to humans using confidence scores you've **checked against real labelled data**.

### 2. The analogy

A school reports "97% of students passed". Sounds great, until you discover that in one small class, only 40% passed. The overall number hid it. You only find that class by **looking class by class**. And to keep the number honest next year, you **re-mark a random sample** of papers from every class, including the ones that "obviously passed".

### 3. The picture

| Risk | Technique |
| --- | --- |
| 97% overall hides 60% on handwritten receipts | Measure accuracy **per document type and per field** before reducing human review |
| "High confidence" outputs might still be wrong in new ways | **Stratified random sampling** of high-confidence outputs, ongoing |
| The model's confidence numbers may not mean much | **Calibrate** field-level confidence against a labelled validation set; set thresholds from that |
| Limited reviewer time | Route **low-confidence** fields and **ambiguous or contradictory** sources to humans first |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Aggregate accuracy** | One overall accuracy number for everything |
| **Segment** | A slice of the data, such as one document type or one field |
| **Stratified random sampling** | Sampling randomly **within each group**, so small groups aren't missed |
| **Field-level confidence** | A confidence score for each extracted field, not just the whole document |
| **Labelled validation set** | Documents where the correct answers are known, used to test the system |
| **Calibration** | Checking that "90% confident" really means right about 90% of the time, and adjusting thresholds |

### 5. Tiny code

Accuracy by segment, the check that "97% overall" skips:

```python
from collections import defaultdict

def accuracy_by_segment(results):
    """results: list of dicts with doc_type, field, correct (bool), from a labelled set."""
    totals, right = defaultdict(int), defaultdict(int)
    for r in results:
        key = (r["doc_type"], r["field"])
        totals[key] += 1
        right[key] += r["correct"]
    for key in sorted(totals):
        print(f"{key}: {right[key] / totals[key]:.0%} of {totals[key]}")
```

Routing with a calibrated threshold:

```python
THRESHOLD = 0.85   # chosen from the labelled validation set, not guessed

NEEDS_HUMAN = {("handwritten", "total")}   # segments whose auto-accepted accuracy failed the check

def route(field_name, value, confidence, source_conflict, doc_type):
    if confidence < THRESHOLD or source_conflict or (doc_type, field_name) in NEEDS_HUMAN:
        return "human_review"
    return "auto_accept"
```

**Check the threshold per segment, too.** A threshold chosen on all the data can still let a weak segment through, for example handwritten documents where Claude is confidently wrong. After choosing it, measure the accuracy of auto-accepted results in each segment, and keep human review for any segment below target.

**Keep sampling what you automated** with a stratified random sample: the same number of auto-accepted results from every document type and field, so small segments are checked as well as big ones:

```python
import random
from collections import defaultdict

def sample_for_audit(auto_accepted, per_segment=5):
    by_seg = defaultdict(list)
    for r in auto_accepted:
        by_seg[(r["doc_type"], r["field"])].append(r)
    return [r for rows in by_seg.values() for r in random.sample(rows, min(per_segment, len(rows)))]
```

Humans review the sample; the error rate they find tells you whether the threshold still holds and shows new kinds of mistakes early.

**Full runnable file:** [lesson32_confidence.py](code/lesson32_confidence.py) accuracy by segment on a labelled set, a threshold chosen from that data and checked per segment, the routing function, and a stratified audit sample.

### 6. Exam tips

- Aggregate accuracy can mask poor performance on specific document types or fields: segment before automating.
- Keep stratified random sampling of high-confidence outputs to measure error rates and catch new error patterns.
- Field-level confidence, calibrated on a labelled validation set, sets review thresholds.
- Route low-confidence and ambiguous or contradictory cases to humans, prioritising limited reviewer capacity.
- Raw self-reported confidence isn't trustworthy until calibrated (compare Lesson 29).

## Lesson 33: Keeping track of where every fact came from

*Exam task 5.6 · Domain 5*

### 1. The idea

In multi-source research, every claim must stay attached to its source, through every summary and every hand-off; conflicting numbers are reported side by side with their sources, not silently resolved; and dates are kept so differences over time aren't mistaken for contradictions.

### 2. The analogy

A newspaper fact-checker. Every sentence in the article is tagged with where it came from. If two reliable reports disagree (one says 40% growth, the other 25%), the article says **both, and who said each**, instead of quietly picking one. And it notices when one figure is from 2023 and the other from 2026: that's not a contradiction, it's **change over time**.

### 3. The picture

| Problem | Fix |
| --- | --- |
| Sources lost when findings are summarised | Subagents output **claim-source mappings** (URL, document name, excerpt); synthesis must keep and merge them |
| Two credible sources give different numbers | **Annotate the conflict** with both sources; let the coordinator decide how to reconcile |
| A 2023 figure and a 2026 figure look like a contradiction | Require **publication or collection dates** in every finding |
| Everything flattened into one style | Render each content type appropriately: financial data as **tables**, news as **prose**, technical findings as **structured lists** |
| Readers can't tell solid from disputed | Separate sections: **well-established** vs **contested** findings |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Provenance** | Where a piece of information came from |
| **Claim-source mapping** | A record linking each claim to its source and the supporting excerpt |
| **Attribution** | Saying who or what a claim comes from |
| **Conflict annotation** | Marking that sources disagree, and listing each version with its source |
| **Temporal data** | Information tied to a date |

### 5. Tiny code

What each research helper returns:

```json
{
  "findings": [
    {
      "claim": "AI-assisted dubbing grew 40% in 2025",
      "source": "https://example.com/industry-report",
      "excerpt": "...dubbing volumes rose 40% year on year...",
      "published": "2026-02-10",
      "method": "survey of 120 studios"
    }
  ]
}
```

How a conflict appears in the analysis, before synthesis:

```json
{
  "topic": "growth of AI dubbing",
  "conflict_detected": true,
  "values": [
    {"value": "40%", "source": "Industry report", "published": "2026-02-10", "method": "studio survey"},
    {"value": "25%", "source": "Trade magazine", "published": "2024-11-02", "method": "estimate"}
  ],
  "note": "Different years and methods; may reflect growth over time, not a contradiction."
}
```

The analysis helper **completes its work** with both values annotated. The **coordinator** decides how to reconcile them before synthesis.

**Full runnable file:** [lesson33_provenance.py](code/lesson33_provenance.py) helpers' findings with provenance, an analysis step that flags the conflict, a coordinator decision, and a sourced synthesis.

### 6. Exam tips

- Summaries lose attribution unless claim-source mappings are preserved and merged.
- Conflicting figures from credible sources: keep both, with attribution. Never pick one arbitrarily.
- Require publication or collection dates, so time differences aren't read as contradictions.
- Reports separate well-established from contested findings, keeping each source's own wording and method.
- Render content by type: tables for financial data, prose for news, structured lists for technical findings.

### Next

Now answer the [Day 29 questions](day29-questions.md).

"""
Lesson 32 (full file): Human review and trustworthy confidence

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  A factory says "98% of our parts pass inspection". But one machine makes 30% bad
  parts, hidden by all the good ones. You only see it if you check machine by
  machine. And after you stop checking every part, you still pull a few at random
  from each machine so you'd notice if things got worse.

The file in 5 parts (no API calls: this is analysis on a labelled sample)
  1. make_labelled_set(): fake extraction results that a person has marked right or
     wrong, each with a confidence score.
  2. accuracy_by_segment(): accuracy per document type x field, not just overall.
  3. choose_threshold(): the lowest confidence threshold whose auto-accepted fields
     reach the target (98%), chosen from the data, not guessed.
  4. check_per_segment(): checks that threshold segment by segment. Handwritten
     totals are overconfident, so they fail and stay with humans (NEEDS_HUMAN).
  5. route() + sample_for_audit(): low confidence, a source conflict or a failing
     segment -> human; auto-accepted results get a stratified random sample, the
     same number from each segment, for ongoing checking.

What happens when it runs
  You see the overall accuracy, the per-segment table, the chosen threshold, the
  segment that fails it, some routing decisions and the audit sample.

Remember for the exam
  - Overall accuracy can hide a bad segment. Check by document type and field.
  - Calibrate confidence thresholds on a labelled validation set.
  - Keep sampling auto-accepted output to catch drift and new error patterns.

Run
  python lesson32_confidence.py

Expected output
  overall accuracy: 98% of 400
  ('handwritten', 'total'): 70% of 20       <- the problem "98% overall" hides
  ('printed', 'date'): 99% of 190
  ('printed', 'total'): 99% of 190
  chosen threshold: 0.76 (auto-accepted fields are 98.2% correct; 99% of fields auto-accepted)
  per-segment check of the chosen threshold:
     auto-accepted ('handwritten', 'total'): 70% of 20  TOO LOW -> keep human review for this segment
     auto-accepted ('printed', 'date'): 100% of 188  OK
     auto-accepted ('printed', 'total'): 99% of 189  OK
  route('total', 1249.5, 0.93, False) -> auto_accept
  route('total', 1249.5, 0.62, False) -> human_review
  route('date', '2026-11-28', 0.97, True) -> human_review
  route('total', 88.0, 0.97, False, 'handwritten') -> human_review
  stratified audit sample: 10 auto-accepted results, 5 from each segment
"""

import random
from collections import defaultdict


def make_labelled_set(seed: int = 7) -> list[dict]:
    """Stand-in for a real labelled set: extraction results checked by a human.
    Printed invoices are easy; handwritten totals are not. Confidence tracks correctness."""
    rng = random.Random(seed)
    rows = []
    for doc_type, field, n, accuracy in [("printed", "total", 190, 0.99), ("printed", "date", 190, 0.99),
                                         ("handwritten", "total", 20, 0.70)]:
        for i in range(n):
            correct = i < round(n * accuracy)
            if doc_type == "handwritten":      # overconfident: wrong answers still score high
                confidence = rng.uniform(0.80, 0.99)
            else:
                confidence = rng.uniform(0.86, 0.99) if correct else rng.uniform(0.40, 0.88)
            rows.append({"doc_type": doc_type, "field": field, "correct": correct,
                         "confidence": round(confidence, 2)})
    return rows


# ---- NEW IN THIS LESSON: accuracy by segment ---------------------------------------
def accuracy_by_segment(results):
    """results: list of dicts with doc_type, field, correct (bool), from a labelled set."""
    totals, right = defaultdict(int), defaultdict(int)
    for r in results:
        key = (r["doc_type"], r["field"])
        totals[key] += 1
        right[key] += r["correct"]
    for key in sorted(totals):
        print(f"{key}: {right[key] / totals[key]:.0%} of {totals[key]}")


# ---- NEW IN THIS LESSON: choose the threshold from data ---------------------------
def choose_threshold(results, target_accuracy: float = 0.98) -> float:
    """Lowest threshold whose auto-accepted fields meet the target accuracy."""
    for t in [x / 100 for x in range(50, 100)]:
        accepted = [r for r in results if r["confidence"] >= t]
        if accepted and sum(r["correct"] for r in accepted) / len(accepted) >= target_accuracy:
            share = len(accepted) / len(results)
            acc = sum(r["correct"] for r in accepted) / len(accepted)
            print(f"chosen threshold: {t:.2f} (auto-accepted fields are {acc:.1%} correct; "
                  f"{share:.0%} of fields auto-accepted)")
            return t
    return 1.0   # nothing is good enough: send everything to humans


def check_per_segment(results, threshold: float, target: float = 0.98) -> set:
    """After choosing a threshold, check auto-accepted accuracy PER segment. Returns failing segments."""
    failing = set()
    for key in sorted({(r["doc_type"], r["field"]) for r in results}):
        seg = [r for r in results if (r["doc_type"], r["field"]) == key and r["confidence"] >= threshold]
        if not seg:
            continue
        acc = sum(r["correct"] for r in seg) / len(seg)
        flag = "OK" if acc >= target else "TOO LOW -> keep human review for this segment"
        print(f"   auto-accepted {key}: {acc:.0%} of {len(seg)}  {flag}")
        if acc < target:
            failing.add(key)
    return failing


def sample_for_audit(auto_accepted, per_segment: int = 5, seed: int = 1) -> list:
    """Stratified random sample of AUTO-ACCEPTED results: the same number from every
    doc_type x field stratum, so small segments are checked too, not just the big ones.
    Humans review these to measure the ongoing error rate and catch new error patterns."""
    rng = random.Random(seed)
    by_seg = defaultdict(list)
    for r in auto_accepted:
        by_seg[(r["doc_type"], r["field"])].append(r)
    sample = []
    for key, rows in sorted(by_seg.items()):
        sample += rng.sample(rows, min(per_segment, len(rows)))
    return sample


THRESHOLD = 0.85   # the lesson's example value; main() replaces it with the one chosen from data
NEEDS_HUMAN = set()  # segments where even high-confidence results must be reviewed


def route(field_name, value, confidence, source_conflict, doc_type="printed"):
    if confidence < THRESHOLD or source_conflict or (doc_type, field_name) in NEEDS_HUMAN:
        return "human_review"
    return "auto_accept"
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    data = make_labelled_set()
    print(f"overall accuracy: {sum(r['correct'] for r in data) / len(data):.0%} of {len(data)}")
    accuracy_by_segment(data)
    THRESHOLD = choose_threshold(data)
    print("per-segment check of the chosen threshold:")
    NEEDS_HUMAN = check_per_segment(data, THRESHOLD)
    for args in [("total", 1249.5, 0.93, False), ("total", 1249.5, 0.62, False),
                 ("date", "2026-11-28", 0.97, True), ("total", 88.0, 0.97, False, "handwritten")]:
        print(f"route{args!r} -> {route(*args)}")
    auto = [r for r in data if r["confidence"] >= THRESHOLD and (r["doc_type"], r["field"]) not in NEEDS_HUMAN]
    audit = sample_for_audit(auto, per_segment=5)
    print(f"stratified audit sample: {len(audit)} auto-accepted results, 5 from each segment")

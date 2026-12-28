"""
Lesson 32 (full file): Human review and trustworthy confidence

What it shows (no API calls: this is the analysis you run on a LABELLED validation set)
  1. "97% accurate overall" can hide a segment that is far worse. Accuracy BY SEGMENT
     (document type x field) shows where humans must still look.
  2. A confidence threshold is CHOSEN from the labelled set (the lowest threshold whose
     auto-accepted fields reach the accuracy you need), not guessed.
  3. Routing: low confidence OR a source conflict -> human review.

Run
  python lesson32_confidence.py

Expected output
  overall accuracy: 98% of 400
  ('handwritten', 'total'): 70% of 20       <- the problem "97% overall" hides
  ('printed', 'date'): 99% of 190
  ('printed', 'total'): 99% of 190
  chosen threshold: 0.76 (auto-accepted fields are 99.7% correct; 98% of fields auto-accepted)
  route('total', 1249.5, 0.93, False) -> auto_accept
  route('total', 1249.5, 0.62, False) -> human_review
  route('date', '2026-11-28', 0.97, True) -> human_review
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
def choose_threshold(results, target_accuracy: float = 0.995) -> float:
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


THRESHOLD = 0.85   # the lesson's example value; main() replaces it with the one chosen from data


def route(field_name, value, confidence, source_conflict):
    if confidence < THRESHOLD or source_conflict:
        return "human_review"
    return "auto_accept"
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    data = make_labelled_set()
    print(f"overall accuracy: {sum(r['correct'] for r in data) / len(data):.0%} of {len(data)}")
    accuracy_by_segment(data)
    THRESHOLD = choose_threshold(data)
    for args in [("total", 1249.5, 0.93, False), ("total", 1249.5, 0.62, False),
                 ("date", "2026-11-28", 0.97, True)]:
        print(f"route{args!r} -> {route(*args)}")

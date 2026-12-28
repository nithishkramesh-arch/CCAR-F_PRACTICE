"""
Lesson 33 (full file): Keeping track of where every fact came from

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  A good journalist writes down where every fact came from. When two sources
  disagree, they don't quietly pick one: they note both and let the editor decide.

The file in 3 parts
  1. HELPER_RESULTS: findings that each carry their provenance: claim, source,
     excerpt, published date and method. Two of them disagree.
  2. analyse(): finds conflicting values on the same topic and records BOTH with
     conflict_detected: true. It finishes its job without choosing a winner.
  3. coordinator_decides() + synthesise(): the coordinator decides how to present
     the conflict, and the final write-up keeps a source next to every claim.

What happens when it runs
  You see the conflict flagged with both values and their sources, the
  coordinator's decision, and a final summary where nothing is unsourced.

Remember for the exam
  - Pass structured claim-source mappings between agents, or attribution is lost
    when findings get summarised.
  - Conflicting figures: keep both, with sources and dates; differences may just
    reflect different times or methods.
  - The subagent reports the conflict; the coordinator reconciles it.

Run
  python lesson33_provenance.py

Expected output (the analysis and decisions are exact; the synthesis wording will vary)
  ----- analysis -----
  {
    "topic": "growth of AI dubbing",
    "conflict_detected": true,
    "values": [ {"claim": "AI-assisted dubbing grew 40% in 2025", "value": "40%", ...},
                {"claim": "AI dubbing is growing about 25% a year", "value": "25%", ...} ],
    "note": "Sources published in different years (2024, 2026), so this may be change over
             time and different methods (estimate; survey of 120 studios)."
  }
  ----- coordinator decision -----
  growth of AI dubbing: report both, newest first: different years and methods
  music tools: single value: report it with its source
  ===== SYNTHESIS =====
  AI-assisted dubbing grew 40% in 2025 (Industry report, 2026-02-10, survey of 120 studios);
  an earlier estimate put growth at about 25% a year (Trade magazine, 2024-11-02) ...

Cost: under a cent on Haiku 5.5 (one call, for the synthesis).
"""

import json
from collections import defaultdict

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

# ---- What each research helper returns: every claim with its provenance --------------
HELPER_RESULTS = [
    {"findings": [{
        "topic": "growth of AI dubbing", "claim": "AI-assisted dubbing grew 40% in 2025", "value": "40%",
        "source": "Industry report", "url": "https://example.com/industry-report",
        "excerpt": "...dubbing volumes rose 40% year on year...",
        "published": "2026-02-10", "method": "survey of 120 studios"}]},
    {"findings": [{
        "topic": "growth of AI dubbing", "claim": "AI dubbing is growing about 25% a year", "value": "25%",
        "source": "Trade magazine", "url": "https://example.com/trade-mag",
        "excerpt": "...we estimate roughly 25% annual growth...",
        "published": "2024-11-02", "method": "estimate"},
        {"topic": "music tools", "claim": "Most surveyed producers use an AI mastering tool", "value": "61%",
         "source": "Producer survey", "url": "https://example.com/producers",
         "excerpt": "...61% use AI-assisted mastering...", "published": "2026-05-20",
         "method": "survey of 800 producers"}]},
]


# ---- NEW IN THIS LESSON: the analysis step flags conflicts; it doesn't resolve them --
def analyse(helper_results: list[dict]) -> list[dict]:
    by_topic = defaultdict(list)
    for result in helper_results:
        for f in result["findings"]:
            by_topic[f["topic"]].append(f)
    analysis = []
    for topic, findings in by_topic.items():
        values = {f["value"] for f in findings}
        entry = {"topic": topic, "conflict_detected": len(values) > 1,
                 "values": [{k: f[k] for k in ("claim", "value", "excerpt", "source", "published", "method", "url")}
                            for f in sorted(findings, key=lambda f: f["published"], reverse=True)]}
        if entry["conflict_detected"]:
            years = sorted({f["published"][:4] for f in findings})
            methods = sorted({f["method"] for f in findings})
            parts = []
            if len(years) > 1:
                parts.append(f"published in different years ({', '.join(years)}), so this may be change over time")
            if len(methods) > 1:
                parts.append(f"different methods ({'; '.join(methods)})")
            entry["note"] = "Sources " + " and ".join(parts) + "." if parts else "Same year and method: needs a human check."
        analysis.append(entry)
    return analysis


def coordinator_decides(entry: dict) -> str:
    """The coordinator, not the analyst, decides how to reconcile a conflict."""
    if not entry["conflict_detected"]:
        return "single value: report it with its source"
    methods = {v["method"] for v in entry["values"]}
    if len(methods) > 1:
        return "report both, newest first: different years and methods"
    return "send to a human: same method, different results"


def synthesise(analysis: list[dict], decisions: dict[str, str]) -> str:
    r = client.messages.create(model=MODEL, max_tokens=800, messages=[{"role": "user", "content": (
        "Write a short summary from this analysis. Put the source, publication date and method "
        "in brackets after EVERY number. For each topic follow the coordinator's decision.\n\n"
        f"Analysis:\n{json.dumps(analysis, indent=2)}\n\nDecisions:\n{json.dumps(decisions, indent=2)}")}])
    return "".join(b.text for b in r.content if b.type == "text")
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    analysis = analyse(HELPER_RESULTS)
    print("----- analysis -----")
    for entry in analysis:
        if entry["conflict_detected"]:
            print(json.dumps(entry, indent=2))
    decisions = {e["topic"]: coordinator_decides(e) for e in analysis}
    print("----- coordinator decision -----")
    for topic, decision in decisions.items():
        print(f"{topic}: {decision}")
    print("\n===== SYNTHESIS =====\n" + synthesise(analysis, decisions))

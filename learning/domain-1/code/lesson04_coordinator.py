"""
Lesson 4 (full file): One coordinator, many helper agents (hand-built, Messages API)

What it shows — the coordinator's four jobs:
  1. SPLIT the topic into subtopics that cover all of it, with no overlap
  2. ROUTE each subtopic to a helper, with everything it needs in its brief
  3. COLLECT the helpers' results (raising an error if a helper fails — no silent gaps)
  4. CHECK FOR GAPS against the original question, and send helpers back for what's missing
  Each helper is a brand-new conversation: it knows ONLY its role and its task.

Run
  python lesson04_coordinator.py

Expected output (wording will vary)
  helper: visual art and design ... done
  helper: music ... done
  ...
  gap check: NONE            (or a list of missing areas, then extra helpers run)
  ===== REPORT =====
  ...

Cost: a few cents on Haiku 5.5 (6–8 calls).
"""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
MAX_GAP_ROUNDS = 2   # safety cap on "send helpers back" rounds


# ---- NEW IN THIS LESSON: a helper = one fresh conversation ------------------------
def run_helper(role: str, task: str) -> str:
    """One helper. It knows ONLY `role` and `task` — no earlier history at all."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=role,                                   # the helper's job description
        messages=[{"role": "user", "content": task}],
    )
    if response.stop_reason != "end_turn":           # don't pass a cut-off answer on as success
        raise RuntimeError(f"Helper stopped early: {response.stop_reason}")
    return "".join(b.text for b in response.content if b.type == "text")
# ---- END NEW ---------------------------------------------------------------------


RESEARCHER = "You are a researcher. Give 3 short, factual points. Cover ONLY the area you're given."


def main() -> None:
    topic = "How AI is changing creative industries"

    # Job 1: SPLIT — distinct pieces that together cover the whole topic
    subtopics = ["visual art and design", "music", "writing and publishing", "film and video"]

    # Jobs 2 + 3: ROUTE each piece to a helper and COLLECT results
    findings: dict[str, str] = {}
    for sub in subtopics:
        findings[sub] = run_helper(RESEARCHER, f"Topic: {topic}. Cover ONLY this area: {sub}.")
        print(f"helper: {sub} ... done")

    # ---- NEW IN THIS LESSON: Job 4 — CHECK FOR GAPS and send helpers back ---------
    for _ in range(MAX_GAP_ROUNDS):
        covered = "\n".join(f"- {s}" for s in findings)
        gaps = run_helper(
            role="You check research coverage. Reply with missing areas, one per line, or NONE.",
            task=(f"Question: {topic}\nAreas already researched:\n{covered}\n"
                  "Which major areas does a complete answer need that are missing?"),
        ).strip()
        print("gap check:", gaps.replace("\n", " | "))
        if gaps.upper().startswith("NONE"):
            break
        for missing in [line.strip("-• ").strip() for line in gaps.splitlines() if line.strip()]:
            findings[missing] = run_helper(RESEARCHER, f"Topic: {topic}. Cover ONLY this area: {missing}.")
            print(f"helper (follow-up): {missing} ... done")
    # ---- END NEW -----------------------------------------------------------------

    # Route the results THROUGH the coordinator into the writer's brief
    notes = "\n\n".join(f"## {sub}\n{text}" for sub, text in findings.items())
    report = run_helper(
        role="You combine research notes into a short report. Use only the notes given.",
        task=f"Topic: {topic}\n\nNotes from other researchers:\n{notes}",
    )
    print("\n===== REPORT =====\n" + report)


if __name__ == "__main__":
    main()

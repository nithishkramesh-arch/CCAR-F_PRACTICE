"""
Lesson 4 (full file): One coordinator, many helper agents (hand-built, Messages API)

HOW THIS WORKS (plain language)
-------------------------------
The analogy: a team lead and new contractors
  A team lead gets a big task. She splits it into pieces, hands each piece to a
  contractor, collects their work, checks nothing is missing, and writes the final
  report. Each contractor is NEW: they know only what's written on their task sheet.

The file in 4 parts
  1. run_helper(role, task): ONE helper. It makes a brand-new conversation with only
     `role` (its job description) and `task`. It knows nothing else, no history.
     If the helper gets cut off (not "end_turn"), it raises an error instead of
     passing half an answer on as if it were complete.
  2. The coordinator's four jobs, in main():
       SPLIT   -> the 4 subtopics (art, music, writing, film)
       ROUTE   -> one run_helper call per subtopic, with the topic in the task
       COLLECT -> results go into the `findings` dictionary
       CHECK FOR GAPS -> a checker helper is shown the question and the areas covered,
                and asked "what's missing?". If it names areas, new helpers research
                them. MAX_GAP_ROUNDS stops this from going on forever.
  3. The writer: all findings are pasted INTO the writer's task. The writer can't
     see the other helpers' work any other way.

What happens when it runs
  4 helpers research -> the gap check says NONE (or names e.g. "gaming", and a 5th
  helper runs) -> the writer combines everything into one report.

Remember for the exam
  Helpers have EMPTY memory. Whatever a helper needs must be in its task text.
  The coordinator is the one that checks coverage; helpers don't know the big picture.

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

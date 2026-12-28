"""
Lesson 30 (full file): Passing errors up through a multi-agent system

What it shows
  1. A helper RECOVERS LOCALLY first: it retries a timed-out search itself.
  2. If it still can't succeed, it reports a STRUCTURED partial failure to the coordinator:
     what failed, what it tried, how many retries, the partial results it DID get, and
     alternatives. Not a bare "error", and never an empty success that hides the gap.
  3. The coordinator keeps going with the other areas, and the final report MARKS the gap
     (coverage notes), instead of failing the whole job or pretending coverage is complete.

  The helpers' searches are faked (film always times out) so you can see the flow;
  Claude writes the final report.

Run
  python lesson30_error_propagation.py

Expected output (wording will vary)
  helper music      : ok (3 findings)
  helper publishing : ok (3 findings)
  helper film       : timeout, retry 1 ...
  helper film       : timeout, retry 2 ...
  helper film       : -> partial_failure (1 partial result)
  {
    "status": "partial_failure",
    "area": "film",
    "failure_type": "timeout",
    ...
  }
  ===== REPORT =====
  ...
  Coverage: Music, publishing: well supported (3 sources each).
  Film: LIMITED: web search timed out; based on 1 source. Treat as provisional.

Cost: under a cent on Haiku 5.5 (one call, for the report).
"""

import json

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
MAX_RETRIES = 2


# Fake search: film always times out after returning one cached result
def web_search(area: str, attempt: int) -> list[dict]:
    if area == "film":
        raise TimeoutError("search timed out after 30s")
    return [{"claim": f"{area.title()} finding {i}", "source": f"https://example.com/{area}/{i}",
             "date": "2026-0{}-10".format(i)} for i in range(1, 4)]


CACHED = {"film": [{"claim": "Two major studios use AI for dubbing",
                    "source": "https://example.com/a", "date": "2026-03-04"}]}


# ---- NEW IN THIS LESSON: recover locally, then report a structured failure -----------
def research_helper(area: str) -> dict:
    query = f"search: AI adoption in {area} 2025-2026"
    for attempt in range(1, MAX_RETRIES + 2):          # 1 try + MAX_RETRIES retries
        try:
            findings = web_search(area, attempt)
            print(f"helper {area:11}: ok ({len(findings)} findings)")
            return {"status": "ok", "area": area, "findings": findings}
        except TimeoutError:
            if attempt <= MAX_RETRIES:
                print(f"helper {area:11}: timeout, retry {attempt} ...")
    partial = CACHED.get(area, [])
    print(f"helper {area:11}: -> partial_failure ({len(partial)} partial result)")
    return {
        "status": "partial_failure",
        "area": area,
        "failure_type": "timeout",
        "attempted": query,
        "retries": MAX_RETRIES,
        "partial_results": partial,
        "alternatives": ["search trade publications only",
                         "use the document-analysis helper on the 2026 industry report"],
    }


def coordinator(areas: list[str]) -> str:
    reports = [research_helper(a) for a in areas]      # one failure doesn't stop the others
    for r in reports:
        if r["status"] != "ok":
            print(json.dumps(r, indent=2))
    report_text = "\n\n".join(json.dumps(r, indent=2) for r in reports)
    r = client.messages.create(model=MODEL, max_tokens=1200, messages=[{"role": "user", "content": (
        "Write a short report on AI in creative industries from these helper results.\n"
        "End with a 'Coverage:' section. For any area with status partial_failure, say it is "
        "LIMITED, why, how many sources it rests on, and that it is provisional. "
        "Never present a partial area as fully covered.\n\n" + report_text)}])
    return "".join(b.text for b in r.content if b.type == "text")
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    print("\n===== REPORT =====\n" + coordinator(["music", "publishing", "film"]))

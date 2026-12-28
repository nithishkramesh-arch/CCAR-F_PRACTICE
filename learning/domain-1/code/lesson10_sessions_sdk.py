"""
Lesson 10 (full file): Pausing, resuming and forking sessions (Claude Agent SDK)

HOW THIS WORKS (plain language)
-------------------------------
The analogy: saving a game
  A session is a saved game: the whole conversation so far.
    RESUME = load the save and keep playing the SAME game.
    FORK   = load the save into a NEW slot, so you can try another path. The
             original save stays exactly as it was.
  The session_id is the name of the save slot.

The file in 4 parts
  1. CODE: a small refund function for Claude to analyse.
  2. run(prompt, options): runs one query and returns (answer, session_id).
     The session_id comes from the ResultMessage at the end of every run.
  3. main(), step 1 (CAPTURE): a normal run analyses the function. We keep its
     session_id as baseline_session_id.
  4. main(), steps 2 and 3:
       FORK twice: ClaudeAgentOptions(resume=baseline_session_id, fork_session=True)
         -> branch 1 plans unit tests, branch 2 plans integration tests.
            Each starts from the same analysis, and neither sees the other.
       RESUME the original: ClaudeAgentOptions(resume=baseline_session_id)
         -> it only knows the analysis; neither branch changed it.
     `base = dict(...)` holds the settings shared by every run (model, no built-in
     tools, a turn limit); `**base` copies them into each ClaudeAgentOptions.

What happens when it runs
  You see the baseline id, two branch answers (each with its own new session id),
  and the original session's summary, which mentions only the analysis.

Remember for the exam
  - resume = continue the same conversation.
  - fork_session=True = a new branch from that point; the original is untouched.
  - Sessions save the CONVERSATION, not your files: if a branch edits files,
    the edits are real for everyone.
  - Terminal versions: claude --resume <name>, claude --continue (the most recent).

Run (needs: pip install claude-agent-sdk — it bundles Claude Code and uses ANTHROPIC_API_KEY)
  python lesson10_sessions_sdk.py

Expected output (wording will vary; IDs are random)
  baseline session: 5b3f2c1a-...
  --- branch: unit tests (session 9a7c...) ---
  I'd test calculate_refund with: a full refund, a partial refund, zero...
  --- branch: integration tests (session 2e1d...) ---
  I'd test the refund flow end to end: request -> approval -> payment API...
  --- back to the baseline (session 5b3f2c1a-...) ---
  We analysed calculate_refund: full refunds for damage, 90% within 30 days, otherwise 0.
  (It knows nothing about the two branches: forks never change the original.)

Cost: a few cents (4 short runs, no tools).
"""

import asyncio

from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, query

MODEL = "claude-haiku-5-5"

CODE = '''
def calculate_refund(order_total, days_since_delivery, damaged):
    if damaged:
        return order_total
    if days_since_delivery <= 30:
        return order_total * 0.9
    return 0
'''


async def run(prompt: str, options: ClaudeAgentOptions) -> tuple[str, str]:
    """Runs one query. Returns (answer, session_id)."""
    answer, session_id = "", ""
    async for message in query(prompt=prompt, options=options):
        if isinstance(message, ResultMessage):         # NEW: the result carries the session ID
            session_id = message.session_id
            answer = message.result or ""
    return answer, session_id


async def main() -> None:
    base = dict(model=MODEL, tools=[], max_turns=3)    # no built-in tools needed here

    # 1. CAPTURE: the baseline analysis
    _, baseline_session_id = await run(
        f"Analyse this refund function. Remember it; I'll ask about tests next.\n{CODE}",
        ClaudeAgentOptions(**base),
    )
    print("baseline session:", baseline_session_id)

    # ---- NEW IN THIS LESSON: two forks from the same baseline ------------------------
    unit_tests_branch = ClaudeAgentOptions(**base, resume=baseline_session_id, fork_session=True)
    integration_branch = ClaudeAgentOptions(**base, resume=baseline_session_id, fork_session=True)

    answer, sid = await run("Plan UNIT tests for the function. 3 bullets.", unit_tests_branch)
    print(f"--- branch: unit tests (session {sid[:8]}...) ---\n{answer}")

    answer, sid = await run("Plan INTEGRATION tests around it. 3 bullets.", integration_branch)
    print(f"--- branch: integration tests (session {sid[:8]}...) ---\n{answer}")

    # 2. RESUME the original: it never saw either branch
    answer, sid = await run(
        "What have we discussed so far? One sentence.",
        ClaudeAgentOptions(**base, resume=baseline_session_id),   # resume, no fork
    )
    print(f"--- back to the baseline (session {sid[:8]}...) ---\n{answer}")
    # ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    asyncio.run(main())

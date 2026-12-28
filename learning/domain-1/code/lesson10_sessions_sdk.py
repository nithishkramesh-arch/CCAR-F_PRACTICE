"""
Lesson 10 (full file): Pausing, resuming and forking sessions (Claude Agent SDK)

What it shows
  1. CAPTURE: every run ends with a ResultMessage that carries session_id.
  2. RESUME:  ClaudeAgentOptions(resume=session_id) continues that SAME conversation,
              with everything it already read and decided.
  3. FORK:    resume=session_id + fork_session=True starts a NEW session that begins
              with a copy of the history. Two forks = two independent branches; the
              original session is unchanged.
  Sessions save the CONVERSATION, not your files: if a branch edits files, the edits are real.

  From the terminal, the same ideas are:
    claude --resume refund-flow-investigation     # continue a named session
    claude --continue                             # continue the most recent one

Run (needs: pip install claude-agent-sdk — it bundles Claude Code and uses ANTHROPIC_API_KEY)
  python lesson10_sessions_sdk.py

Expected output (wording will vary; IDs are random)
  baseline session: 5b3f2c1a-...
  --- branch: unit tests (session 9a7c...) ---
  I'd test calculate_refund with: a full refund, a partial refund, zero...
  --- branch: integration tests (session 2e1d...) ---
  I'd test the refund flow end to end: request -> approval -> payment API...
  --- back to the baseline (session 5b3f2c1a-...) ---
  Two forks were explored in separate sessions; this one only knows the analysis.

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

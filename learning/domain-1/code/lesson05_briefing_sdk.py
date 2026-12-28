"""
Lesson 5 (full file): Briefing helper agents with the Claude Agent SDK

What it shows
  - The coordinator gets GOALS and a QUALITY BAR, not step-by-step instructions.
  - allowed_tools must include "Task", or the coordinator can't start helpers (subagents).
  - Each helper (AgentDefinition) has:
      description -> read by the COORDINATOR to choose which helper to use
      prompt      -> read by the HELPER: how to do its job
      tools       -> only what that job needs (the writer gets no search tools)
  - Helpers start with an empty memory, so the coordinator must put the range,
    findings and sources INTO each brief.
  - Structured findings (claim, source, date) keep provenance through the hand-off.

Run (needs: pip install claude-agent-sdk — it bundles Claude Code and uses ANTHROPIC_API_KEY)
  python lesson05_briefing_sdk.py

Expected output (wording will vary)
  [coordinator] starting helpers...
  [tool] Task ...            (one line per helper the coordinator starts)
  ===== FINAL REPORT =====
  ... each point followed by its source ...

Note: on a simple topic the coordinator may decide to do the work itself — a prompt
is a request, not a guarantee (that's Lesson 6). Cost: a few cents.
"""

import asyncio
from claude_agent_sdk import (
    AgentDefinition,
    AssistantMessage,
    ClaudeAgentOptions,
    ResultMessage,
    ToolUseBlock,
    query,
)

MODEL = "claude-haiku-5-5"

# ---- NEW IN THIS LESSON: coordinator options + the helper catalogue ---------------
options = ClaudeAgentOptions(
    model=MODEL,
    # The coordinator's own job: goals and a quality bar, NOT steps
    system_prompt=(
        "You coordinate research. Goal: a short report covering EVERY major area of the topic. "
        "Quality bar: each point names its source. "
        "Delegate research to the 'researcher' helper, one area per helper, and start "
        "independent helpers together in one reply. "
        "Each helper starts with an empty memory: write the exact area to cover in its brief. "
        "Then give ALL findings, with their sources, to the 'writer' helper in its brief."
    ),
    allowed_tools=["Task"],  # without "Task", the coordinator can't start helpers
    agents={
        # The catalogue: the coordinator reads each DESCRIPTION to choose a helper
        "researcher": AgentDefinition(
            description="Researches ONE assigned area of a topic and returns sourced findings.",
            prompt=(
                "Research only the area named in your brief. Return JSON: a list of findings, "
                "each with claim, source and date. Don't research other areas."
            ),
            tools=["WebSearch", "WebFetch"],  # only what this job needs
        ),
        "writer": AgentDefinition(
            description="Writes the final report from findings given in its brief.",
            prompt="Use ONLY the findings in your brief. Keep every source next to its claim.",
            tools=[],  # no search tools, so it can't wander off researching
        ),
    },
    max_turns=20,  # safety cap for the whole run
)
# ---- END NEW ---------------------------------------------------------------------

# What a good structured brief / result looks like (from the lesson), for reference:
EXAMPLE_FINDINGS = {
    "goal": "A 1-page report on AI in creative industries",
    "findings": [
        {"claim": "AI tools are now common in music production",
         "source": "https://example.com/survey", "date": "2026-08-14"},
        {"claim": "Publishers are adding AI disclosure rules",
         "source": "Annual industry report, p. 12", "date": "2026-05-02"},
    ],
}


async def main() -> None:
    print("[coordinator] starting helpers...")
    async for message in query(prompt="Research how AI is changing creative industries",
                               options=options):
        # Show which tools the coordinator calls (Task = starting a helper)
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, ToolUseBlock):
                    print(f"[tool] {block.name} {str(block.input)[:100]}")
        # The coordinator's final answer
        if isinstance(message, ResultMessage):
            print("\n===== FINAL REPORT =====")
            print(message.result)


if __name__ == "__main__":
    asyncio.run(main())

"""
Lesson 5 (full file): Briefing helper agents with the Claude Agent SDK

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  Lesson 4's team lead, but now the Agent SDK is the office manager. You don't write
  the loop or call helpers yourself. You hand the SDK:
    - the lead's job description (system_prompt)
    - a catalogue of contractors she may hire (agents)
  and the SDK runs everything.

The file in 4 parts
  1. system_prompt: the coordinator's GOAL and QUALITY BAR ("cover every area",
     "every point names its source"), not step-by-step instructions.
  2. allowed_tools: the exam guide says "Task" (the tool that starts a helper) must be
     listed. In the current SDK the list PRE-APPROVES tools so they run without a
     permission prompt; the helper tool now shows up as "Agent". The helpers' WebSearch
     and WebFetch are pre-approved too, because in a script nobody can approve them.
  3. agents={...}: the catalogue. Each AgentDefinition has:
       description -> read by the COORDINATOR to choose who to hire
       prompt      -> read by the HELPER: how to do its job
       tools       -> what that helper may use (the writer gets NONE, so it
                      can't wander off searching)
  4. main(): query(...) starts the run and gives you messages as they happen.
       AssistantMessage + ToolUseBlock -> we print each tool call ("Task" = a helper
                                          being started)
       ResultMessage                   -> the final answer
     `async for` just means "messages arrive over time; handle each as it comes".

What happens when it runs
  The coordinator starts researcher helpers (often several at once), gets their
  JSON findings, starts the writer with all findings in its brief, and returns the
  report. On a simple topic it may do the work itself: a prompt is a request,
  not a guarantee.

Remember for the exam
  - The coordinator needs "Task" in allowed_tools (exam wording; the SDK pre-approves with it).
  - description = how the coordinator CHOOSES; prompt = how the helper WORKS.
  - Give each helper only the tools its job needs.

Run (needs: pip install claude-agent-sdk — it bundles Claude Code and uses ANTHROPIC_API_KEY)
  python lesson05_briefing_sdk.py

Expected output (wording will vary)
  [coordinator] starting helpers...
  [tool] Agent ...           (one line per helper the coordinator starts; older SDKs: Task)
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
    # Exam wording: "Task" must be allowed for helpers to start. Current SDK: allowed_tools
    # PRE-APPROVES tools (no permission prompt). In a script nobody can approve prompts, so
    # the helpers' WebSearch/WebFetch must be pre-approved too, or their calls are denied.
    allowed_tools=["Task", "Agent", "WebSearch", "WebFetch"],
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
                if isinstance(block, ToolUseBlock):   # helper starts show as "Agent" (older: "Task")
                    print(f"[tool] {block.name} {str(block.input)[:100]}")
        # The coordinator's final answer
        if isinstance(message, ResultMessage):
            print("\n===== FINAL REPORT =====")
            print(message.result)


if __name__ == "__main__":
    asyncio.run(main())

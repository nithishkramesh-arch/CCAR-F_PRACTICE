# Day 3 (Thu Dec 24): Lessons

Questions for today: [Day 3 questions](day03-questions.md)

**Contents**

- [Lesson 5: Briefing helper agents](#lesson-5-briefing-helper-agents)

## Lesson 5: Briefing helper agents
*Exam task 1.3 · Domain 1*

### 1. The idea

In the Agent SDK, a coordinator spawns helpers with the **Task** tool, and because a helper doesn't inherit the coordinator's conversation, every finding it needs must be written into the brief it receives.

### 2. The analogy

Hiring a contractor through an agency. The agency’s **catalogue** lists each type of contractor and what they do; that’s `AgentDefinition`. When you hire one, you hand them a **work order**; that’s the Task prompt. The contractor arrives knowing nothing about your house. Whatever isn’t on the work order, they don’t know. If you need three contractors, you call the agency **once** and book all three for the same morning, not one per day.

### 3. The picture

1. The coordinator reads the catalogue: each helper’s `description`.
2. It decides which helpers this job needs.
3. It writes each helper a work order with **all** the facts it needs, and sends independent orders **in one reply**, so they run in parallel.
4. Each helper works alone, with only its own tools, and returns a result.
5. The coordinator combines the results, or briefs the next helper with them.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Agent SDK** | Anthropic’s Python library for building agents. It runs the loop from Lessons 1–3 for you |
| **Task tool** | The built-in tool a coordinator calls to start a helper |
| **allowedTools** | In the exam guide: the tools an agent may use, and a coordinator's list must include `"Task"` to start helpers. In the current SDK it is a **pre-approval** list (these run without asking); `tools` and `disallowed_tools` control which tools exist |
| **AgentDefinition** | A helper’s catalogue entry: `description` (when to use it), `prompt` (its job description), `tools` (what it may use) |
| **Brief / work order** | The prompt the coordinator writes when it starts a helper |
| **Parallel spawning** | Several Task calls in **one** coordinator reply, so the helpers run at the same time |

### 5. Tiny code

The Agent SDK version of Lesson 4. Now **Claude is the coordinator** and decides the split itself. Save as `exercise-4-research/lesson5.py`.

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition, ResultMessage

options = ClaudeAgentOptions(
    model="claude-haiku-5-5",
    # The coordinator's own job: goals and a quality bar, NOT step-by-step steps
    system_prompt=(
        "You coordinate research. Goal: a short report covering EVERY major area "
        "of the topic. Quality bar: each point names its source. Start independent "
        "helpers together in one reply."
    ),
    allowed_tools=["Task", "WebSearch", "WebFetch"],  # pre-approved, so the run isn't blocked
    agents={
        # The catalogue: the coordinator reads each description to choose
        "researcher": AgentDefinition(
            description="Researches ONE assigned area of a topic and returns sourced findings.",
            prompt=(
                "Research only the area in your brief. Return JSON: a list of "
                "findings, each with claim, source and date."
            ),
            tools=["WebSearch", "WebFetch"],  # only what this job needs
        ),
        "writer": AgentDefinition(
            description="Writes the final report from findings given in its brief.",
            prompt="Use ONLY the findings in your brief. Keep every source next to its claim.",
            tools=[],  # no search tools, so it can't wander off researching
        ),
    },
)

async def main() -> None:
    async for message in query(prompt="Research how AI is changing creative industries", options=options):
        if isinstance(message, ResultMessage):
            print(message.result)  # the coordinator's final answer

asyncio.run(main())
```

**What to look for:** run it and watch the coordinator start several `researcher` helpers in the same turn, then pass their findings into the `writer`’s brief. You wrote no loop and no split; the SDK runs the loop and Claude decides the split.

> **Exam wording vs the current SDK.** The exam guide calls the spawning tool `Task` and says it must be in `allowedTools`: use that in the exam. In the current Agent SDK:
> - The tool appears as `Agent` in `tool_use` blocks (`Task` in the startup tool list), so match both names if you detect subagent calls in code.
> - `allowed_tools` **pre-approves** tools; it doesn't make them exist. Tools not listed still exist but go through the permission check, and in a script with nobody to ask, calls that need approval are **denied**. That's why the helpers' `WebSearch` and `WebFetch` are pre-approved above. To remove tools, use `tools` or `disallowed_tools`.
> - An `AgentDefinition` with no `tools` field inherits all available tools; list them to restrict a helper.

**A good brief for the writer looks like this:** content and metadata kept in separate fields, so no source gets lost.

```json
{
  "goal": "A 1-page report on AI in creative industries",
  "findings": [
    {"claim": "AI tools are now common in music production", "source": "https://example.com/survey", "date": "2026-08-14"},
    {"claim": "Publishers are adding AI disclosure rules", "source": "Annual industry report, p. 12", "date": "2026-05-02"}
  ]
}
```

**Full runnable file:** [lesson05_briefing_sdk.py](code/lesson05_briefing_sdk.py) shows the coordinator and both helpers as one Agent SDK program.

### 6. Exam tips

**The rules the exam checks:**

- `allowedTools` must include `"Task"` for a coordinator to start helpers (the guide's wording; see the box in section 5 for the current SDK).
- Helpers don't inherit the coordinator's conversation, its system prompt, or each other's results: whatever they need goes in the brief. (In the current SDK a helper does still get the project's CLAUDE.md and its tool definitions.)
- Pass **complete** findings, as structured data with metadata (source, date, page) kept separate from content.
- **Parallel** = several Task calls in **one** reply. Spread across several turns, they run one after another.
- Brief with **goals and quality criteria**, not procedures, so helpers can adapt to what they find.
- Give each helper only the tools its job needs.
- **Fork-based sessions** let you explore two different approaches from one shared analysis, without either affecting the other. Lesson 10 covers this in full.

### Next

Now answer the [Lesson 5 questions](day03-questions.md#lesson-5-questions).

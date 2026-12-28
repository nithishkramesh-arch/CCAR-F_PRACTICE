# Domain 1 revision notes

A dense summary of Lessons 1–10. Use it for your 15-minute daily revision and before the Domain 1 quiz, not for first-time learning.

## The essentials

Domain 1 is 27% of the CCAR-F exam, about 16 of 60 questions, so it gets the first two weeks (Dec 22 to Jan 4). Exam: Feb 9. Pass mark: 720 of 1,000.

**The five principles behind most right answers.** The guide’s 12 sample questions all reward the same judgment:

| Principle | What the right answer usually looks like | The tempting wrong answer |
| --- | --- | --- |
| Guarantees need code | A hook or programmatic gate | A stronger system prompt |
| Fix the root cause first | Better tool descriptions, clearer criteria | A new classifier or routing layer |
| Errors carry context | Structured error with type, attempt, partial results | Generic failure, silent empty result, or crash everything |
| Least privilege | A small scoped tool for the common case | Give the agent every tool |
| Context is explicit | Pass findings in the prompt as structured data | Assume the subagent already knows |

Names such as `Task`, `allowedTools` and `fork_session` follow the exam guide. The SDK may spell some differently in its current version, so check the [Agent SDK docs](https://docs.claude.com/en/docs/agent-sdk/overview) when you build. For the exam, use the guide’s names.

## 1.1 Agentic loops

The loop keeps running while Claude asks for a tool (`stop_reason == "tool_use"`) and stops only when Claude says it is done (`stop_reason == "end_turn"`).

**Analogy.** A manager and an assistant. The manager (Claude) says “get me the customer record”. The assistant (your code) fetches it and hands it back. The manager reads it and asks for the next thing, or says “done, here is the answer”. Your code never decides when the work is finished; it only obeys the signal.

**The four steps of each turn:**

1. Send the messages and tools to Claude.
2. Inspect `stop_reason`.
3. If `tool_use`: run each requested tool, append Claude’s reply and the tool results to the history, and loop.
4. If `end_turn`: return the final text.

**Model-driven vs pre-configured.** In an agentic loop Claude chooses the next tool from the context. A fixed sequence (step A, then B, then C) is a pipeline, not an agent. The exam expects you to know which one a scenario needs.

```python
import anthropic

client = anthropic.Anthropic()

def run_agent(user_text: str, tools: list[dict], tool_impls: dict) -> str:
    messages = [{"role": "user", "content": user_text}]
    while True:
        response = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=2048,
            tools=tools,
            messages=messages,
        )
        # Always keep Claude's turn in history, including its tool_use blocks
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")

        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    output = tool_impls[block.name](**block.input)
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,  # links result to request
                        "content": str(output),
                    })
            # All results go back in ONE user message
            messages.append({"role": "user", "content": results})
            continue

        # max_tokens or another reason: handle explicitly, never guess
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")
```

In production, add a safety cap on iterations as a guard against runaway loops. It is a backstop, not the stopping rule.

**Traps the exam uses (wrong answers that look right):**

- Stopping when the reply “sounds finished”, such as parsing for words like “done”. Natural language is not a reliable signal.
- Treating an iteration cap (“stop after 5 turns”) as *the* stopping mechanism.
- Stopping because the reply contains text. Claude often writes text *and* asks for a tool in the same turn.
- Not appending the tool results to history. Claude then cannot reason about what it just learned.

**Explain it back:** why does checking for text in the response break the loop?

## 1.2 Coordinator and subagents

In a hub-and-spoke system, every message between subagents goes through the coordinator, and subagents never talk to each other directly.

**Analogy.** A project lead with four specialists who sit in separate rooms. The lead splits the work, briefs each specialist on paper, collects their reports, spots gaps, and sends someone back out if needed. The specialists never see each other’s notes unless the lead hands them over.

**What the coordinator owns:**

- **Decomposition:** splitting the request into subtasks that cover the *whole* topic.
- **Selection:** choosing which subagents a query actually needs, not running the full pipeline every time.
- **Routing:** passing every result through itself, for observability and consistent error handling.
- **Aggregation and refinement:** checking the combined result for gaps, re-delegating targeted follow-ups, and re-running synthesis until coverage is enough.

**Isolated context.** A subagent starts with an empty memory. It does not inherit the coordinator’s conversation, and it does not remember its own previous run.

**Partition the scope.** Give each subagent a distinct subtopic or source type, so two agents don’t research the same thing.

**Traps the exam uses:**

- **Narrow decomposition.** Sample question 7: “creative industries” split into digital art, graphic design and photography only. Every subagent worked perfectly, and the report still missed music, writing and film. The fault is the coordinator’s split, not the downstream agents.
- Letting subagents call each other directly. That loses observability and consistent error handling.
- Always invoking every subagent. A simple question shouldn’t pay for the full pipeline.

**Explain it back:** in sample question 7, why are “improve the search agent’s queries” and “loosen the analysis agent’s filters” both wrong?

## 1.3 Spawning subagents and passing context

A coordinator spawns subagents through the `Task` tool, so `"Task"` must be in its `allowedTools` (the exam's wording; in the current SDK the tool shows as `Agent`, and `allowed_tools` pre-approves rather than restricts), and every fact a subagent needs must be written into its prompt.

**Analogy.** Hiring a contractor for one job. They arrive knowing nothing about your house. Whatever you don’t write on the work order, they won’t know.

**AgentDefinition** describes each subagent type: a `description` (the coordinator reads this to choose whom to call), a system `prompt`, and the `tools` it may use.

```python
import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition

options = ClaudeAgentOptions(
    system_prompt=(
        "You coordinate research. Goal: a cited report covering every major "
        "area of the topic. Quality bar: each claim has a source and a date."
    ),
    allowed_tools=["Task", "WebSearch", "WebFetch"],  # guide: "Task" must be here; SDK: pre-approves these
    agents={
        "web-searcher": AgentDefinition(
            description="Finds web sources for ONE assigned subtopic.",
            prompt="Search only your assigned subtopic. Return JSON findings.",
            tools=["WebSearch", "WebFetch"],
        ),
        "synthesizer": AgentDefinition(
            description="Combines findings it is given into a cited report.",
            prompt="Use only the findings in your prompt. Keep every source.",
            tools=[],  # no search tools: it must not go off researching
        ),
    },
)

async def main():
    async for message in query(prompt="Research AI in creative industries", options=options):
        print(message)

asyncio.run(main())
```

**What a good hand-off to the synthesizer contains.** The findings themselves, as structured data, with content and metadata kept apart:

```json
{
  "findings": [
    {
      "claim": "AI tools are used in most new music production workflows",
      "excerpt": "...",
      "source": "https://example.com/report",
      "published": "2026-08-14"
    }
  ]
}
```

Structured hand-offs keep the source attached to each claim, so attribution survives synthesis.

**Parallel spawning.** To run three searches at once, the coordinator emits three `Task` calls in **one** response. Spreading them across three turns runs them one after another.

**Brief with goals, not steps.** Tell a subagent the goal and the quality bar (“cover pricing and regulation, cite primary sources”), not a rigid procedure. It can then adapt to what it finds.

**Fork-based sessions** let you branch two explorations from one shared analysis. Section 1.7 covers this.

**Traps the exam uses:**

- Assuming a subagent can see the coordinator’s history or a previous subagent’s output.
- Exam framing (guide wording): forgetting `"Task"` in `allowedTools`, so delegation never happens. In the current SDK the tool is called `Agent` and `allowed_tools` only pre-approves tools, so check the docs when you build.
- Passing findings as one prose blob, which loses which source said what.
- Emitting `Task` calls in separate turns when they could run in parallel.

**Explain it back:** the synthesizer produces a report with no citations. List two causes this section points to.

## 1.4 Enforcing workflow order and handing off

When a step must always happen first, such as verifying identity before a refund, enforce it in code: a prompt instruction still fails some of the time.

**Analogy.** A bank teller is *told* to check ID before paying out. A vault door *physically won’t open* without the badge scan. When money is involved, you want the door, not the instruction.

**Prompt guidance vs programmatic enforcement:**

|  | Prompt instruction | Programmatic gate or hook |
| --- | --- | --- |
| Reliability | Probabilistic: works most of the time | Deterministic: works every time |
| Use for | Preferences, style, soft ordering | Identity checks, money, compliance |
| Fails as | Agent skips the step in some percentage of cases | Call is blocked and an error goes back to the agent |

```python
class SupportSession:
    PROTECTED = {"lookup_order", "process_refund"}

    def __init__(self):
        self.verified_customer_id: str | None = None

    def run_tool(self, name: str, args: dict) -> tuple[dict, bool]:
        """Returns (result, is_error). is_error goes on the tool_result block."""
        # Gate: no order or refund operation before verification
        if name in self.PROTECTED and self.verified_customer_id is None:
            return {"error": "Customer not verified.",
                    "what_to_do": "Ask for the customer's email, call get_customer, then retry."}, True
        if name == "get_customer":
            customer = get_customer(**args)
            if "customer_id" in customer:
                self.verified_customer_id = customer["customer_id"]
                return customer, False
            return customer, True
        result = TOOL_FUNCTIONS[name](**args)
        return result, "error" in result
```

The gate returns an error the agent can act on (“call get\_customer first”), so the agent recovers instead of crashing.

**Multi-concern requests.** “My order is late *and* I was charged twice.” Split it into separate items, investigate each (in parallel where possible, sharing the verified customer context), then reply with one combined resolution.

**Structured hand-off to a human.** The human agent can’t see the transcript, so the escalation must carry everything they need:

```json
{
  "customer_id": "C-10482",
  "issue": "Duplicate charge on order 77120",
  "root_cause": "Payment retried after gateway timeout; both captures succeeded",
  "amount": 1499.00,
  "actions_taken": ["Verified customer", "Confirmed two captures in billing"],
  "recommended_action": "Refund one capture of 1499.00",
  "escalation_reason": "Refund exceeds agent limit"
}
```

**Traps the exam uses:**

- “Make the system prompt say verification is mandatory” or “add few-shot examples” when a mistake costs money. Sample question 1: the gate (answer A) wins.
- A routing classifier that limits *which* tools are available. That controls availability, not order, which isn’t the problem.
- Escalating with “customer is upset, please help”. The human then starts from zero.

**Explain it back:** in your own words, when is a prompt instruction good enough, and when is it not?

## 1.5 Agent SDK hooks

Hooks are your code that the SDK runs at fixed moments (events). The exam focuses on the two around a tool call: `PreToolUse` can block a call before it happens, and `PostToolUse` can clean up a result before Claude reads it. Other events exist, such as `UserPromptSubmit` (before Claude sees a user message: can block it or add context), `Stop`, `SubagentStop` and `PreCompact`.

**Analogy.** Airport security. The X-ray before the gate (`PreToolUse`) stops forbidden items no matter what the passenger says. The baggage handler after the flight (`PostToolUse`) repacks every bag into the same standard tray before it reaches you.

**PreToolUse: block a policy violation and redirect.**

```python
from claude_agent_sdk import ClaudeAgentOptions, HookMatcher

REFUND_LIMIT = 500

async def block_large_refunds(input_data, tool_use_id, context):
    amount = input_data["tool_input"].get("amount", 0)
    if amount > REFUND_LIMIT:
        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": (
                    f"Refunds over ${REFUND_LIMIT} need a human. "
                    "Call escalate_to_human with a hand-off summary."
                ),
            }
        }
    return {}  # no decision: normal permission rules apply

options = ClaudeAgentOptions(
    hooks={
        "PreToolUse": [
            HookMatcher(matcher="mcp__support__process_refund", hooks=[block_large_refunds])
        ]
    }
)
```

The denial reason tells the agent what to do next, so the block becomes a redirect to escalation, not a dead end.

**PostToolUse: normalise messy data.** Three MCP tools return dates as a Unix timestamp, an ISO 8601 string and `"12/03/2026"`. A `PostToolUse` hook converts them all to one format, so the agent never has to reason about formats.

```python
from datetime import datetime, timezone

def to_iso(value) -> str:
    """Normalise Unix, ISO 8601 or DD/MM/YYYY dates to ISO 8601 UTC."""
    if isinstance(value, (int, float)):  # Unix timestamp
        return datetime.fromtimestamp(value, tz=timezone.utc).isoformat()
    try:
        return datetime.fromisoformat(value).isoformat()
    except ValueError:
        return datetime.strptime(value, "%d/%m/%Y").replace(tzinfo=timezone.utc).isoformat()
```

Wire `to_iso` into a `PostToolUse` hook on the MCP tools. The hook returns the cleaned result in `hookSpecificOutput.updatedToolOutput` (which replaces the output); `additionalContext` would only add a note. PostToolUse runs only when the tool succeeds. Full example: Lesson 8.

**Which one to choose:**

- Rule must hold every time (money, compliance, safety) → hook.
- Preference or style → prompt.

**Traps the exam uses:**

- “Add to the system prompt: never refund more than $500.” Probabilistic, so wrong when compliance is required.
- Asking the agent to normalise data formats itself. That’s unreliable and wastes context.
- A block that returns no reason. The agent can’t recover or escalate.

**Explain it back:** why is the $500 rule a hook and not a prompt, and what should the hook tell the agent?

## 1.6 Breaking work into steps

Use a fixed sequence (prompt chaining) when the steps are known in advance, and dynamic decomposition when each step depends on what the last one found.

**Analogy.** A car service follows a fixed checklist: oil, brakes, tyres, every time. A detective plans the next move from the last clue. Use the checklist for predictable work and the detective for open-ended investigation.

|  | Prompt chaining (fixed) | Dynamic decomposition (adaptive) |
| --- | --- | --- |
| Steps known up front? | Yes | No, they emerge |
| Example | Review each file, then one cross-file pass | “Add tests to a legacy codebase” |
| Strength | Predictable, easy to debug | Adapts to discoveries |
| Risk | Misses what wasn’t planned | Can wander without a clear goal |

**Large code reviews.** Reviewing 14 files in one pass dilutes attention: some files get detail, some get nothing, and feedback contradicts itself. Instead:

1. One pass per file, for local issues.
2. A separate integration pass, for data flow across files.

**Open-ended tasks.** For “add comprehensive tests to a legacy codebase”:

1. Map the structure first.
2. Find the high-impact areas, such as payment logic or code with no tests.
3. Make a prioritised plan.
4. Adapt the plan as you discover dependencies.

**Traps the exam uses:**

- “Use a model with a larger context window” to fix a diluted review. More room doesn’t fix attention quality (sample question 12).
- “Run three passes and keep issues found twice.” That suppresses real bugs found only once.
- “Make developers split their PRs.” That moves the burden instead of fixing the system.
- A fixed pipeline for an open-ended investigation.

**Explain it back:** give one task from your own work that suits a fixed chain and one that needs dynamic decomposition.

## 1.7 Resuming and forking sessions

Resume a session when its earlier context is still true, fork it to try two approaches from the same starting point, and start fresh with a summary when the old tool results are stale.

**Analogy.** A paused video game. Continue from your save if nothing has changed. Copy the save into two slots to try two strategies. But if the game was patched since you saved, start a new game with notes on what you learned, because the old save describes a world that no longer exists.

**Resume a named session (Claude Code CLI):**

```bash
claude --resume refund-flow-investigation
```

**Fork from a shared baseline (Agent SDK):**

```python
from claude_agent_sdk import ClaudeAgentOptions

# Same codebase analysis, two independent branches
branch_a = ClaudeAgentOptions(resume=baseline_session_id, fork_session=True)
branch_b = ClaudeAgentOptions(resume=baseline_session_id, fork_session=True)
# Branch A explores integration tests, branch B unit tests.
# Neither branch changes the baseline's or the other's conversation.
# Files on disk are shared: use separate worktrees if both branches edit files.
```

**Choosing:**

| Situation | Do this |
| --- | --- |
| Prior context still valid | Resume the session |
| A few files changed since | Resume, and tell the agent exactly which files changed, so it re-checks only those |
| Many files changed; old tool results are stale | Start fresh, inject a structured summary of the key findings |
| Compare two approaches from the same analysis | Fork the session |

**Traps the exam uses:**

- Resuming after big code changes without telling the agent. It trusts stale file contents.
- Re-exploring the whole codebase when only two files changed.
- Running both experiments in one session, so the second is biased by the first.

**Explain it back:** you analysed a repo yesterday and 30 files changed overnight. Resume or start fresh, and why?

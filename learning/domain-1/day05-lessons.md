# Day 5 (Mon Dec 28): Lessons

Questions for today: [Day 5 questions](day05-questions.md)

**Contents**

- [Lesson 8: Hooks, checking every tool call](#lesson-8-hooks-checking-every-tool-call)

## Lesson 8: Hooks, checking every tool call
*Exam task 1.5 · Domain 1*

### 1. The idea

A hook is your code running automatically around every tool call: a **PreToolUse** hook can block a call before it runs, and a **PostToolUse** hook can clean up a result before Claude reads it.

### 2. The analogy

An airport.

- **Security before the gate (PreToolUse):** every passenger is scanned before boarding. A forbidden item is stopped, whatever the passenger says, and they’re sent to the right desk instead.
- **Baggage handling after the flight (PostToolUse):** bags arrive from many airlines in different shapes. Handlers put every bag on the same belt in the same way before you collect it.

The passengers (Claude) never have to remember the rules. The airport enforces them every time.

### 3. The picture

One tool call, with both hooks:

1. Claude asks for `process_refund` with `amount: 800`.
2. **PreToolUse hook** runs: is the amount over $500? Yes → **deny**, with the reason “Refunds over $500 need a human; call escalate\_to\_human.” The tool never runs.
3. Claude reads the reason and escalates instead.
4. For an allowed call, the tool runs and returns raw data, say a date as `1766361600`.
5. **PostToolUse hook** runs: converts it to `2025-12-22T00:00:00+00:00`.
6. Claude only ever sees the clean version.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Hook** | A function the Agent SDK calls automatically at a set moment |
| **PreToolUse** | Runs **before** a tool call. Can allow it or deny it |
| **PostToolUse** | Runs **after** a tool call. Can inspect or transform the result |
| **Matcher** | Which tools a hook applies to, such as only `process_refund` |
| **Normalise** | Convert different formats into one standard format |
| **Unix timestamp** | A date written as seconds since 1970, like `1766361600` |

**How Lesson 6’s gate relates:** the gate is the same idea written inside your own loop. Hooks are the Agent SDK’s built-in place for such checks.

### 5. Tiny code

**PreToolUse in the Agent SDK:** block refunds over $500 and redirect. Save as `exercise-1-support-agent/lesson8_hooks.py`.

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
    return {}  # empty = allow

options = ClaudeAgentOptions(
    hooks={
        "PreToolUse": [
            HookMatcher(matcher="mcp__support__process_refund", hooks=[block_large_refunds])
        ]
    }
)
```

The denial reason is the important line. It turns a block into a **redirect**, so Claude knows what to do next.

**PostToolUse, the same idea in your own loop:** run every result through a cleaner before Claude sees it.

```python
from datetime import datetime, timezone

STATUS_NAMES = {1: "processing", 2: "shipped", 3: "delivered"}

def normalise(result: dict) -> dict:
    clean = dict(result)
    if isinstance(clean.get("expected"), int):       # Unix timestamp -> ISO date
        clean["expected"] = datetime.fromtimestamp(
            clean["expected"], tz=timezone.utc
        ).date().isoformat()
    if isinstance(clean.get("status"), int):         # numeric code -> word
        clean["status"] = STATUS_NAMES.get(clean["status"], "unknown")
    return clean

# In the loop, right after running a tool:
output = normalise(TOOL_FUNCTIONS[block.name](**block.input))
```

The Agent SDK also has a `PostToolUse` hook for this. Check the [Agent SDK docs](https://docs.claude.com/en/docs/agent-sdk/overview) for how it returns a changed result; the exam tests the pattern, not the field names.

**Full runnable files:**

- [lesson08_hooks_sdk.py](code/lesson08_hooks_sdk.py) the PreToolUse hook in a complete Agent SDK program, with your tools as an in-process MCP server.
- [lesson08_normalise_loop.py](code/lesson08_normalise_loop.py) normalise() inside the full Messages API loop.

### 6. Exam tips

- **Guaranteed rule → hook. Preference → prompt.** Same principle as Lesson 6.
- **PreToolUse** blocks policy violations and redirects (refund too large → escalate).
- **PostToolUse** normalises mixed formats from different tools (Unix time, ISO dates, numeric status codes) before the model reasons about them.

### Next

Now answer the [Lesson 8 questions](day05-questions.md#lesson-8-questions).

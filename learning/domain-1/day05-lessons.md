# Day 5 (Mon Dec 28): Lessons

Questions for today: [Day 5 questions](day05-questions.md)

**Contents**

- [Lesson 8: Hooks, code that runs at fixed moments](#lesson-8-hooks-code-that-runs-at-fixed-moments)

## Lesson 8: Hooks, code that runs at fixed moments
*Exam task 1.5 · Domain 1*

### 1. The idea

A hook is your code that the Agent SDK runs automatically at a fixed moment in the agent's life: before or after a tool call, when the user sends a message, when the agent stops, and a few others. The exam focuses on the two moments around a tool call: a **PreToolUse** hook can block a call before it runs, and a **PostToolUse** hook can clean up a result before Claude reads it.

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
| **Hook** | A function the Agent SDK calls automatically at a fixed moment (an *event*) |
| **PreToolUse** | Runs **before** a tool call. Can allow it or deny it |
| **PostToolUse** | Runs **after** a tool call **succeeds**. Can inspect or replace the result (`updatedToolOutput`) or add a note to it (`additionalContext`) |
| **Matcher** | Which tools a hook applies to, such as only `process_refund`. Matches tool names only |
| **Normalise** | Convert different formats into one standard format |
| **Unix timestamp** | A date written as seconds since 1970, like `1766361600` |

**How Lesson 6’s gate relates:** the gate is the same idea written inside your own loop. Hooks are the Agent SDK’s built-in place for such checks.

**Other hook moments (good to know; the exam focuses on the two above):**

| Event | When it runs | Typical use |
| --- | --- | --- |
| `UserPromptSubmit` | The user sends a message, before Claude sees it | Block an off-topic request (`"decision": "block"` + `"reason"`; the reason is shown to the **user**, not to Claude), or tell Claude something such as the user's level (`additionalContext`) |
| `PostToolUseFailure` | A tool call fails (PostToolUse only fires on success) | Log or handle tool errors |
| `Stop` / `SubagentStop` | The agent or a helper is about to finish | Block finishing until a check passes (`"decision": "block"` + `"reason"`, which Claude reads and acts on); save state; collect a helper's result |
| `PreCompact` | Before the conversation is summarised | Archive the full transcript first |

**Example: keep an agent on one topic.** An agent that only explains AI topics has no amount or threshold to check, so the hook goes on the *user's message* instead of a tool call:

```python
AI_WORDS = ("ai", "machine learning", "neural", "llm", "model", "agent", "prompt")

async def stay_on_topic(input_data, tool_use_id, context):
    prompt = input_data["prompt"].lower()
    if not any(word in prompt for word in AI_WORDS):
        return {
            "decision": "block",                          # Claude never sees this message
            "reason": "I only explain AI topics. Try asking about models, agents or prompting.",
        }
    return {}                                             # on topic: let it through

options = ClaudeAgentOptions(
    hooks={"UserPromptSubmit": [HookMatcher(hooks=[stay_on_topic])]}
)
```

The keyword list is deliberately crude, to keep the example short: it would block "what's a GPU?". A real version would ask a small, cheap model "is this about AI?" inside the hook. The point is *where* the check lives: in code, before Claude reads the message, so a clever prompt can't talk its way past it. If you only want to *steer* rather than refuse, use the system prompt instead; a hook is for a rule that must always hold.

A hook is ordinary code, so it can only check what code can check exactly: an amount, a URL, a tool name, an empty field. A fuzzy judgement such as "is this about AI?" needs a model, either in the prompt or called from inside the hook.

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
    return {}  # empty = no decision: the normal permission rules apply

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

**PostToolUse in the Agent SDK:** the same cleaner, as a real hook. It runs after every successful `mcp__support__*` tool call and replaces the result before Claude reads it.

```python
import json

async def normalise_results(input_data, tool_use_id, context):
    raw = input_data["tool_response"]                    # what the tool returned
    blocks = raw["content"] if isinstance(raw, dict) else raw
    try:
        data = json.loads(blocks[0]["text"])             # our tools return JSON text
    except (KeyError, IndexError, TypeError, json.JSONDecodeError):
        return {}                                        # not JSON (e.g. a plain confirmation): leave it alone
    clean = [{"type": "text", "text": json.dumps(normalise(data))}]
    return {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "updatedToolOutput": clean,                  # for an MCP tool: a list of content blocks
        }
    }

options = ClaudeAgentOptions(
    hooks={"PostToolUse": [HookMatcher(matcher="mcp__support__.*", hooks=[normalise_results])]}
)
```

Three details: `updatedToolOutput` **replaces** the result (for an MCP tool, the hooks reference says to return a string or a list of content blocks), while `additionalContext` only **adds a note** to it. The `try/except` matters: the matcher covers *every* support tool, and if the hook crashes on a non-JSON result, the SDK passes the original result through with only a warning. And PostToolUse runs only when the tool succeeds; failures go to `PostToolUseFailure`.

**Full runnable files:**

- [lesson08_hooks_sdk.py](code/lesson08_hooks_sdk.py) the PreToolUse hook in a complete Agent SDK program, with your tools as an in-process MCP server.
- [lesson08_normalise_loop.py](code/lesson08_normalise_loop.py) normalise() inside the full Messages API loop.
- [lesson08_normalise_sdk.py](code/lesson08_normalise_sdk.py) the PostToolUse hook above, in a complete Agent SDK program.

### 6. Exam tips

- **Guaranteed rule → hook. Preference → prompt.** Same principle as Lesson 6.
- **PreToolUse** blocks policy violations and redirects (refund too large → escalate).
- **PostToolUse** normalises mixed formats from different tools (Unix time, ISO dates, numeric status codes) before the model reasons about them.

### Next

Now answer the [Lesson 8 questions](day05-questions.md#lesson-8-questions).

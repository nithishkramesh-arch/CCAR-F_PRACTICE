# Day 26 (Tue Jan 26): Lessons

Questions for today: [Day 26 questions](day26-questions.md)

**Contents**

- [Lesson 28: Keeping key facts safe in long conversations](#lesson-28-keeping-key-facts-safe-in-long-conversations)

## Lesson 28: Keeping key facts safe in long conversations

*Exam task 5.1 · Domain 5 (15% of the exam)*

### 1. The idea

In a long conversation the context fills up, summaries lose exact numbers, and facts in the middle get overlooked, so pull the important facts into a small structured block that's sent every turn, and trim bulky tool results down to what matters.

### 2. The analogy

A doctor during a long hospital stay. The patient's file grows to hundreds of pages. Nobody rereads it all every morning. Instead there's a **one-page summary card** at the front: allergies, current medicines and doses, key test results with **exact numbers**. If someone summarised "potassium 6.2" as "potassium a bit high", the next doctor might make a dangerous decision. The card keeps the exact facts, and lives **at the front**, where nobody can miss it.

### 3. The picture

What goes wrong in long contexts, and the fix:

| Problem | Example | Fix |
| --- | --- | --- |
| **Progressive summarisation** loses details | "Refund of $1,499.00 promised by Friday" becomes "customer wants money back" | Keep a **case facts** block outside the summary, sent every turn |
| **Lost in the middle** | Findings buried in the middle of a long input get missed | Put a key-findings summary **at the start**, with clear section headers |
| **Tool results pile up** | Each order lookup returns 40+ fields; only 5 matter | **Trim** tool outputs to the relevant fields before adding them to history |
| **Verbose upstream agents** | A subagent sends 3 pages of reasoning to a synthesiser with little room | Make upstream agents return **structured** key facts, citations and relevance scores |

Also remember: you must send the **complete** conversation history each request (Lesson 2), and tool **definitions** use context too. That's one more reason for fewer tools (Lesson 13).

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Context window** | The maximum amount of text Claude can consider in one request |
| **Progressive summarisation** | Repeatedly summarising older parts of a conversation to save space |
| **Lost in the middle** | Models reliably use the start and end of long inputs, but may miss the middle |
| **Case facts block** | A small structured list of exact facts (amounts, dates, IDs, statuses), kept outside the summary |
| **Sliding window** | Keeping only the most recent part of the history, plus the important facts |
| **Trimming** | Removing irrelevant fields from tool results |

### 5. Tiny code

A case-facts block plus trimmed tool output. Save as `exercise-1-support-agent/lesson28.py`.

```python
import json

case_facts = {}   # exact facts, never summarised

RELEVANT_ORDER_FIELDS = ["order_id", "status", "expected", "total", "return_eligible"]

def trim_order(raw: dict) -> dict:
    """An order lookup returns 40+ fields; keep only what a return needs."""
    return {k: raw[k] for k in RELEVANT_ORDER_FIELDS if k in raw}

def remember(order: dict) -> None:
    case_facts[f"order {order['order_id']}"] = order

def build_system_prompt() -> str:
    # The case facts go FIRST, so they're never lost in the middle
    return (
        "CASE FACTS (exact, authoritative):\n"
        + json.dumps(case_facts, indent=2)
        + "\n\nYou are a support agent. Use the case facts above for amounts, dates and IDs."
    )

# In the loop, after running lookup_order:
raw = lookup_order(**block.input)
order = trim_order(raw)
remember(order)
output = order            # the trimmed version goes into the tool_result
# and every call uses system=build_system_prompt()
```

**Multi-issue sessions:** keep one entry per issue (order ID, amount, status) in a separate structured layer, so issue A's facts don't get blended with issue B's as the conversation grows.

**Aggregated inputs** (e.g. a synthesiser receiving 6 subagent reports): put a short key-findings summary at the very top, then each report under a clear header such as `## Report 3: pricing data (source, date)`.

**Sliding window:** in a long chat you can also keep only the last few turns of history. The case-facts block is what keeps the exact numbers when old turns, and their tool results, drop out of the window.

**Full runnable file:** [lesson28_case_facts.py](code/lesson28_case_facts.py) a support chat where a 43-field order lookup is trimmed to 5 fields and saved as case facts, with a sliding window that drops old turns; type facts to see the system prompt.

### 6. Exam tips

- Summaries lose numbers, percentages, dates and customer expectations. Keep a "case facts" block outside the summary.
- Lost in the middle: key findings at the start, detailed sections under explicit headers.
- Trim verbose tool output to the relevant fields **before** it accumulates.
- Subagents should return structured data with metadata (dates, sources, method), not long reasoning, when the downstream agent has a small budget.
- Always send the full history; remember tool definitions use context too.

### Next

Now answer the [Lesson 28 questions](day26-questions.md#lesson-28-questions).

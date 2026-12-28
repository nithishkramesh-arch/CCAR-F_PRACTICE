# Day 9 (Fri Jan 1): Lessons

Questions for today: [Day 9 questions](day09-questions.md)

**Contents**

- [Lesson 11: Writing tool descriptions Claude can't misread](#lesson-11-writing-tool-descriptions-claude-cant-misread)

## Lesson 11: Writing tool descriptions Claude can't misread

*Exam task 2.1 · Domain 2 (18% of the exam)*

### 1. The idea

Claude chooses a tool mostly by reading its description, so each description must say clearly what the tool does, what it takes, what it returns, and when to use it instead of a similar tool.

### 2. The analogy

Two doors in an office building, labelled only **"Records"** and **"Files"**. Visitors keep walking into the wrong one. Now relabel them: **"Customer records: look up a customer by email or phone"** and **"Order files: look up an order by order number (e.g. 77120)"**. Nobody gets lost any more. Same rooms, better signs.

In Lesson 2 you learned the description is the **menu**. This lesson is about writing a menu nobody can misread.

### 3. The picture

How Claude picks between tools:

1. Claude reads the user's message.
2. It compares the message with every tool's **name and description**.
3. It picks the tool whose description fits best.
4. If two descriptions sound alike, its choice becomes a coin toss, and wrong choices show up in your logs.

Fixes, from cheapest to biggest:

1. **Expand** vague descriptions (formats, examples, boundaries).
2. **Rename** a tool so its name matches its real job.
3. **Split** a do-everything tool into focused tools with clear inputs and outputs.

**The five things a strong tool description contains:**

1. **Purpose:** what the tool does, in one sentence.
2. **Input format:** what to pass in, and in what shape.
3. **Example:** a sample input, such as `priya@example.com`.
4. **Output:** what comes back, such as customer_id, name and verified status.
5. **Boundary:** when *not* to use it, or which tool to use instead.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Tool selection** | Claude deciding which tool to call for a request |
| **Misrouting** | Claude calling the wrong tool because two tools look alike |
| **Boundary** | A line in the description saying when **not** to use the tool, or which tool to use instead |
| **Functional overlap** | Two tools whose descriptions claim the same job |
| **Input/output contract** | A clear statement of what a tool takes and what it gives back |
| **Keyword-sensitive instruction** | A system-prompt line that ties a word to a tool, e.g. "for any *analysis*, use analyze_content" |

### 5. Tiny code

A weak pair of tools, then a strong pair. Save as `exercise-1-support-agent/lesson11.py` and try the same questions on both versions.

```python
# WEAK: Claude can't tell these apart
weak_tools = [
    {"name": "get_customer", "description": "Retrieves customer information",
     "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}},
    {"name": "lookup_order", "description": "Retrieves order details",
     "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}},
]

# STRONG: purpose, input format, example, output, and a boundary for each
strong_tools = [
    {
        "name": "get_customer",
        "description": (
            "Finds ONE customer by email address or phone number. "
            "Use this FIRST to identify who is asking. "
            "Example: 'I'm priya@example.com'. Returns customer_id, name, verified status. "
            "Do NOT use for order numbers; use lookup_order for those."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "email_or_phone": {"type": "string", "description": "e.g. priya@example.com or +91 98765 43210"}
            },
            "required": ["email_or_phone"],
        },
    },
    {
        "name": "lookup_order",
        "description": (
            "Looks up ONE order by its 5-digit order number, e.g. 77120. "
            "Use when the customer mentions an order. Returns status, items and expected delivery date. "
            "Do NOT use to find a customer; use get_customer for emails or phone numbers."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "5 digits, e.g. 77120"}},
            "required": ["order_id"],
        },
    },
]
```

**Try it:** send "Check my order #12345" to an agent with `weak_tools`, then with `strong_tools`. Print which tool Claude picks each time.

**Rename and split, when expanding isn't enough:**

| Before | Problem | After |
| --- | --- | --- |
| `analyze_content` and `analyze_document`, near-identical descriptions | Overlap: Claude can't choose | Rename `analyze_content` to `extract_web_results`, with a web-only description |
| One `analyze_document` that "does everything with documents" | Too generic: unclear inputs and outputs | Split into `extract_data_points`, `summarize_content`, `verify_claim_against_source` |

**Check the system prompt too.** A line like "For any analysis, use analyze_content" can override a well-written description, because Claude follows the keyword. Remove or reword such lines.

**Full runnable file:** [lesson11_tool_descriptions.py](code/lesson11_tool_descriptions.py) sends the same questions to the weak and the strong tool sets and prints which tool Claude picks for each.

### 6. Exam tips

- Tool descriptions are the **main** way Claude chooses tools. Minimal descriptions cause unreliable selection between similar tools.
- A good description has: purpose, input format, an example query, edge cases, and a **boundary** (when to use the other tool).
- Overlapping tools: rename and rewrite so each has one clear job.
- Do-everything tools: split into purpose-specific tools with clear input/output contracts.
- Keyword-heavy system-prompt lines can quietly override good descriptions. Review them.
- First fix for misrouting is almost always **better descriptions**, not few-shot examples, routing layers, classifiers or merging tools.
- **Split or consolidate?** Split a tool that does *different jobs with different outputs* (an `analyze_document` that extracts, summarises and verifies). Consolidate tools that do *related actions on the same resource* (`create_pr`, `review_pr`, `merge_pr` → one `pull_request` tool with an `action` parameter) when there are too many tools to choose from well.

### Next

Now answer the [Lesson 11 questions](day09-questions.md#lesson-11-questions).

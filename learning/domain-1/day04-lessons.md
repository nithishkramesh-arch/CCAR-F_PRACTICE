# Day 4 (Fri Dec 25): Lessons

Questions for today: [Day 4 questions](day04-questions.md)

**Contents**

- [Lesson 6: Rules that must never break](#lesson-6-rules-that-must-never-break)
- [Lesson 7: Several problems at once, and handing over to a human](#lesson-7-several-problems-at-once-and-handing-over-to-a-human)

## Lesson 6: Rules that must never break
*Exam task 1.4, part 1 · Domain 1*

### 1. The idea

When a step must **always** happen before another, such as verifying the customer before any refund, enforce it in your code, because an instruction in the prompt will still be skipped some of the time.

### 2. The analogy

A bank. A cashier is **told** to check ID before paying out. Most days, they do. But a tired cashier, a confident customer, a busy queue, and once in a while the check gets skipped. The vault door, by contrast, **physically won’t open** without a badge scan, however convincing the customer is.

A prompt instruction is the cashier’s training. A gate in code is the vault door. When money or identity is involved, you want the door.

### 3. The picture

How a gate sits inside your Lesson 3 loop:

1. Claude asks to run `process_refund`.
2. **Before running it**, your code checks: has `get_customer` already returned a verified customer?
3. **Yes** → run the refund normally.
4. **No** → don’t run it. Return an error result that tells Claude what to do first: “Verify the customer with get\_customer.”
5. Claude reads the error, calls `get_customer`, then tries the refund again, and this time it passes.

The gate never crashes the agent. It **redirects** it.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Prompt-based guidance** | Telling Claude a rule in words. Works most of the time, not every time |
| **Programmatic enforcement** | A check in code. Works every time |
| **Deterministic** | Same input, same result, every time. Code is deterministic; a model’s choices are not |
| **Probabilistic** | Usually right, occasionally wrong. Prompt instructions are probabilistic |
| **Prerequisite gate** | A check that blocks a tool until a required earlier step has finished |

### 5. Tiny code

A gate added to the tool-running part of your Lesson 3 loop. Save as `exercise-1-support-agent/lesson6.py`.

```python
class SupportSession:
    """Remembers facts for ONE conversation, so the gate can check them."""

    PROTECTED = {"lookup_order", "process_refund"}  # need a verified customer first

    def __init__(self):
        self.verified_customer_id: str | None = None

    def run_tool(self, name: str, args: dict) -> tuple[dict, bool]:
        """Returns (result, is_error)."""
        # THE GATE: protected tools are blocked until verification has happened
        if name in self.PROTECTED and self.verified_customer_id is None:
            return {
                "error": "Customer not verified.",
                "what_to_do": "Call get_customer first, then retry this tool.",
            }, True

        if name == "get_customer":
            customer = get_customer(**args)
            if "customer_id" in customer:  # verification succeeded
                self.verified_customer_id = customer["customer_id"]
            return customer, False

        return TOOL_FUNCTIONS[name](**args), False
```

In your loop, replace `TOOL_FUNCTIONS[block.name](**block.input)` with `session.run_tool(block.name, block.input)`, and pass `is_error` into the tool result:

```python
output, is_error = session.run_tool(block.name, block.input)
results.append({
    "type": "tool_result",
    "tool_use_id": block.id,
    "content": json.dumps(output),
    "is_error": is_error,  # tells Claude this call was refused
})
```

**Try it:** ask “Refund order 77120” **without** giving an email. Watch the gate refuse, and watch Claude ask the customer for their email instead of refunding blindly. Then give an email and watch it pass.

**Full runnable file:** [lesson06_gate.py](code/lesson06_gate.py) puts all of this together with a chat you can type into.

### 6. Exam tips

**The decision rule the exam tests:**

| If the rule is... | Use |
| --- | --- |
| A preference, style or soft order (“be friendly”, “summarise first”) | Prompt instruction |
| Something with financial, legal or safety consequences (“verify before refund”) | Programmatic gate or hook |

When a question says the agent skips a required step “in X% of cases” and the mistake costs money, the answer is almost always **code enforcement**. Stronger wording, capital letters and few-shot examples are the tempting wrong answers, because they’re all still probabilistic.

### Next

Now answer the [Lesson 6 questions](day04-questions.md#lesson-6-questions).

## Lesson 7: Several problems at once, and handing over to a human
*Exam task 1.4, part 2 · Domain 1*

### 1. The idea

When one message holds several problems, split them, investigate each, and answer them all together; and when a case must go to a human, hand over a structured summary, because the human can’t see the conversation.

### 2. The analogy

**A doctor’s visit.** A patient says: “My knee hurts, and I’ve had a cough for a week.” A good doctor checks both, then gives one plan covering both. A bad one treats the knee and sends the patient home still coughing.

**A hospital shift change.** The night doctor hands patients to the morning doctor with a written **handover sheet**: who the patient is, what’s wrong, what’s been done, what to do next. The morning doctor wasn’t there last night. Without the sheet, they’d start from zero and repeat every test.

### 3. The picture

**Several problems in one message:**

1. Split the message into separate issues: issue A (late order) and issue B (double charge).
2. Verify the customer **once**, and share that context across both issues.
3. Investigate A and B, in parallel where they don’t depend on each other.
4. Reply **once**, resolving both.

**Handing over to a human:**

1. The agent decides it must escalate (Lesson 29 covers *when*).
2. It fills in a structured summary: who, what, why, what was done, what to do next.
3. The human reads the summary and acts straight away, without reading the whole conversation.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Multi-concern request** | One message containing two or more separate problems |
| **Decompose** | Split into separate items that can each be handled |
| **Shared context** | Facts gathered once (like the verified customer) and reused for every issue |
| **Escalation** | Passing a case to a human |
| **Hand-off summary** | The structured note sent with an escalation |
| **Root cause** | The real reason a problem happened, not just its symptom |

### 5. Tiny code

The neat trick: make the **tool’s schema** demand the summary. Required fields strongly guide Claude to fill in every part of the hand-off; add `"strict": True` to the tool (Lesson 24) to make the API enforce them. Add this tool to your Lesson 6 tools list. Save as `exercise-1-support-agent/lesson7.py`.

```python
escalate_tool = {
    "name": "escalate_to_human",
    "strict": True,   # the API enforces the required fields (Lesson 24)
    "description": (
        "Hands the case to a human agent. The human CANNOT see this conversation, "
        "so the summary must contain everything they need to act immediately."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "customer_id": {"type": "string"},
            "issues": {
                "type": "array",
                "description": "Every separate problem the customer raised",
                "items": {"type": "string"},
            },
            "root_cause": {"type": "string", "description": "Why it happened, if found"},
            "amount": {"type": "number", "description": "Money involved, if any"},
            "actions_taken": {"type": "array", "items": {"type": "string"}},
            "recommended_action": {"type": "string"},
            "reason_for_escalation": {"type": "string"},
        },
        "required": ["customer_id", "issues", "actions_taken",
                     "recommended_action", "reason_for_escalation"],
        "additionalProperties": False,   # strict schemas list every allowed field
    },
}
```

And one line for the system prompt, so Claude splits mixed requests:

```python
SYSTEM = (
    "If a customer raises more than one problem, list each one separately, "
    "investigate every one, and resolve all of them in a single reply."
)
```

**Try it:** send “I’m priya@example.com. Order 77120 is late AND I was charged twice.” Check that the reply handles **both**. Then make your refund tool fail and confirm the escalation summary lists both issues.

**Full runnable file:** [lesson07_escalation.py](code/lesson07_escalation.py) adds the escalation tool and multi-issue prompt to the Lesson 6 gate, with a $500 refund limit.

### 6. Exam tips

- **Multi-issue messages:** split into distinct items, investigate each (in parallel where possible, sharing context), then give **one** combined resolution.
- **Hand-offs:** the human doesn’t have the transcript. A good summary has the customer ID, the issue, the root cause, any amount, what was done, and a recommended action.

### Next

Now answer the [Lesson 7 questions](day04-questions.md#lesson-7-questions).

# Day 10 (Mon Jan 4): Lessons

Questions for today: [Day 10 questions](day10-questions.md)

**Contents**

- [Lesson 12: Tool errors that tell Claude what to do next](#lesson-12-tool-errors-that-tell-claude-what-to-do-next)

## Lesson 12: Tool errors that tell Claude what to do next

*Exam task 2.2 · Domain 2*

### 1. The idea

When a tool fails, return a **structured** error, saying what kind of failure it was, whether retrying could help, and a plain explanation, so Claude can choose the right next step instead of guessing.

### 2. The analogy

Two delivery drivers come back without your parcel.

- Driver 1 says: **"Failed."** You don't know whether to wait, call again, or give up.
- Driver 2 says: **"The road was closed for 20 minutes; I'll try again shortly"**, or **"The address doesn't exist; please check it"**, or **"This item needs ID on delivery; you must be home."**

Each of Driver 2's answers leads to a different action. A good tool error is Driver 2.

### 3. The picture

The four kinds of failure and what Claude should do about each:

| Category | Example | Retry? | What Claude should do |
| --- | --- | --- | --- |
| **Transient** | Timeout, service briefly down | Yes | Try again, maybe after a short wait |
| **Validation** | Order ID has letters in it | After fixing input | Correct the input or ask the user |
| **Business** | Refund outside the 30-day policy | No | Explain the policy kindly to the customer |
| **Permission** | Agent not allowed to see payroll | No | Stop, or escalate |

And one case that is **not** an error at all:

| Case | Example | What Claude should do |
| --- | --- | --- |
| **Valid empty result** | Search ran fine; no orders match | Tell the user nothing was found. Don't retry |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **isError** | The MCP flag that marks a tool result as a failure (in the plain API, `is_error` on the tool_result) |
| **errorCategory** | Which of the four kinds of failure this is |
| **isRetryable** | `true` if trying again could work, `false` if it never will |
| **Uniform error** | The same generic message for every failure, like "Operation failed". Bad: Claude can't react properly |
| **Access failure** | The tool couldn't do its job (timeout, crash). Different from a successful search with no results |
| **Local recovery** | A subagent retrying a transient failure itself before telling the coordinator |

### 5. Tiny code

A helper that builds structured errors, used inside a tool. Save as `exercise-1-support-agent/lesson12.py`.

```python
import json

def tool_error(category: str, retryable: bool, message: str, **extra) -> dict:
    """A structured error Claude can act on."""
    return {"isError": True, "errorCategory": category,
            "isRetryable": retryable, "message": message, **extra}

def process_refund(order_id: str, amount: float, days_since_delivery: int) -> dict:
    if not order_id.isdigit():
        return tool_error("validation", True, "Order ID must be digits only, e.g. 77120.")
    if days_since_delivery > 30:
        return tool_error(
            "business", False,
            "Refunds are only possible within 30 days of delivery.",
            customer_message="This order is past our 30-day refund window, so I can't refund it.",
        )
    try:
        return {"refund_id": payments_api_refund(order_id, amount), "status": "done"}
    except TimeoutError:
        return tool_error("transient", True, "Payments service timed out. Safe to retry.")

def search_orders(email: str) -> dict:
    orders = orders_db_find(email)          # a successful query
    return {"orders": orders, "count": len(orders)}   # count 0 is NOT an error
```

When you send a result back, mark failures for Claude:

```python
result = process_refund(**block.input)
results.append({
    "type": "tool_result",
    "tool_use_id": block.id,
    "content": json.dumps(result),
    "is_error": result.get("isError", False),
})
```

**Notice the business error** carries `isRetryable: False` **and** a customer-friendly sentence, so Claude neither wastes retries nor blurts out an internal message.

**Subagents: recover locally, report the rest.** A search subagent that hits a timeout should retry it itself first. Only if it still can't succeed does it report to the coordinator, saying what failed, what it tried, and any partial results it did get. Lesson 30 goes deeper into this.

**Full runnable file:** [lesson12_structured_errors.py](code/lesson12_structured_errors.py) runs three scenarios: a timeout Claude retries, a business rule it must not retry, and an empty search that isn't an error.

### 6. Exam tips

- Return **structured** errors: `errorCategory` (transient, validation, business, permission), `isRetryable`, and a readable message.
- A generic "Operation failed" stops Claude making good recovery decisions.
- Business-rule failures: `isRetryable: false` plus a customer-friendly explanation.
- **Empty results are not errors.** "No orders found" from a working search is a success with zero matches; a timeout is an access failure. Don't mix them up.
- Subagents retry transient failures locally and only pass up what they can't fix, with what was attempted and partial results.

### Next

Now answer the [Lesson 12 questions](day10-questions.md#lesson-12-questions).

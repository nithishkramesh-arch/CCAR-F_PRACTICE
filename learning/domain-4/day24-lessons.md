# Day 24 (Fri Jan 22): Lessons

Questions for today: [Day 24 questions](day24-questions.md)

**Contents**

- [Lesson 26: The Message Batches API](#lesson-26-the-message-batches-api)
- [Lesson 27: Independent reviewers and multi-pass review](#lesson-27-independent-reviewers-and-multi-pass-review)

## Lesson 26: The Message Batches API

*Exam task 4.5 · Domain 4*

### 1. The idea

The Message Batches API processes many requests at **half the price**, but results can take up to 24 hours with no guaranteed speed, so use it for work nobody is waiting for, and never for something that blocks a person.

### 2. The analogy

Sending clothes to a laundry service. Drop off a big bag in the evening and it's done by tomorrow, cheaper than washing each shirt yourself. But you wouldn't send the shirt you need for a meeting **in an hour**. And each item has a **tag number**, so you know which shirt is whose when the bag comes back.

### 3. The picture

| Workflow | Someone waiting? | Use |
| --- | --- | --- |
| Pre-merge check that blocks developers | Yes | **Synchronous API** |
| Overnight technical-debt report | No | **Batch API** |
| Weekly compliance audit | No | **Batch API** |
| Nightly test generation | No | **Batch API** |
| Agent that needs tool calls mid-task | — | **Not batch**: a batch request can't run *your* tools and continue |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Message Batches API** | Submit many requests together; about 50% cheaper; done within 24 hours |
| **Synchronous** | You send a request and wait for the answer right away |
| **SLA** | Service level agreement: the promised maximum time |
| **custom_id** | Your own label on each request, used to match it with its result |
| **Latency-tolerant** | Fine to wait hours for the result |

### 5. Tiny code

Submit, then later collect results and resubmit only the failures. Save as `exercise-3-extraction/lesson26.py`.

```python
import anthropic

client = anthropic.Anthropic()

docs = {"inv-001": "text of invoice 1...", "inv-002": "text of invoice 2..."}

batch = client.messages.batches.create(requests=[
    {
        "custom_id": doc_id,                       # your tag, to match results later
        "params": {
            "model": "claude-haiku-5-5",
            "max_tokens": 1000,
            "tools": [extract_invoice],
            "tool_choice": {"type": "tool", "name": "extract_invoice"},
            "messages": [{"role": "user", "content": f"Extract this invoice:\n\n{text}"}],
        },
    }
    for doc_id, text in docs.items()
])
print("submitted:", batch.id)

# Later (minutes or hours), once processing has ended:
failed = []
for entry in client.messages.batches.results(batch.id):
    if entry.result.type == "succeeded":
        save(entry.custom_id, entry.result.message)
    else:
        failed.append(entry.custom_id)            # only these go again
print("resubmit:", failed)
```

**Handling failures:** resubmit **only** the failed `custom_id`s, changed where needed. For example, split a document that was too long for the context into chunks.

**Test on a sample first:** before sending 10,000 documents, refine the prompt on 20–50. Every mistake you fix on the sample saves thousands of failed requests.

**SLA arithmetic:** your SLA is 30 hours, and a batch can take up to 24. So each document must be submitted within 6 hours of arriving. Submitting a batch **every 4 hours** means the worst case is 4 + 24 = 28 hours, inside the SLA.

**Full runnable file:** [lesson26_batches.py](code/lesson26_batches.py) submit and collect as two commands, matching results by custom_id and resubmitting only failures.

### 6. Exam tips

- Batches: about 50% cheaper, up to 24-hour processing, **no guaranteed latency**.
- Good for non-blocking work (overnight reports, weekly audits, nightly test generation); bad for blocking work (pre-merge checks).
- A batch request can't do multi-turn tool calling: it can't run *your* (client-side) tools mid-request and continue. (Server tools such as web search run on Anthropic's side and are the exception.)
- `custom_id` matches requests to results; results can come back in any order.
- Resubmit only failures, with fixes (such as chunking oversized documents).
- Refine the prompt on a sample before large volumes.

## Lesson 27: Independent reviewers and multi-pass review

*Exam task 4.6 · Domain 4*

### 1. The idea

A model reviewing its own work in the same session tends to agree with itself, so use a **separate instance** that never saw the original reasoning, and split big reviews into per-file passes plus an integration pass.

### 2. The analogy

Proofreading your own essay: you read what you **meant** to write, not what's on the page. A friend who's never seen it catches the typos instantly. Same writer, same skill: the difference is a fresh pair of eyes.

### 3. The picture

```mermaid
flowchart LR
    G["Instance 1<br/>generates code"] --> CODE["The code<br/>(no reasoning attached)"]
    CODE --> R["Instance 2<br/>reviews it fresh"]
    R --> F["Findings,<br/>each with confidence"]
    F --> H{"Low confidence?"}
    H -- yes --> HUM["Human reviewer"]
    H -- no --> AUTO["Automatic comment"]
```

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Self-review** | The same session checking its own output |
| **Independent instance** | A new conversation with no access to the generator's reasoning |
| **Multi-pass review** | Several focused passes instead of one big one |
| **Verification pass** | A pass where the model reports a confidence for each finding |
| **Calibrated routing** | Sending findings to humans or automation based on confidence |

### 5. Tiny code

```python
def generate(task: str) -> str:
    return ask(f"Write Python code for: {task}")            # instance 1

def independent_review(code: str) -> str:
    # A brand-new conversation: it sees ONLY the code, not the generator's reasoning
    return ask(
        "Review this code for bugs and security issues. For each finding give "
        "file, line, issue, severity, and your confidence (high/medium/low).\n\n" + code
    )

code = generate("parse refund requests from CSV")
print(independent_review(code))
```

For large changes, combine this with Lesson 9: per-file passes for local issues, then an integration pass for cross-file data flow.

**Full runnable file:** [lesson27_independent_review.py](code/lesson27_independent_review.py) runs a self-review and an independent review of the same generated code, side by side.

### 6. Exam tips

- The generating session keeps its reasoning and rarely questions its own decisions.
- An independent instance catches subtle issues better than "review carefully" instructions or extended thinking in the same session.
- Large reviews: per-file passes plus a separate integration pass, avoiding attention dilution and contradictory findings.
- A verification pass with self-reported confidence per finding helps route review attention. (Self-reported confidence is a routing aid, not proof; Lesson 32 covers calibrating it.)

### Next

Now answer the [Day 24 questions](day24-questions.md).

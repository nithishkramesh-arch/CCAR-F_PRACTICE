# Day 1 (Tue Dec 22): Lessons

Questions for today: [Day 1 questions](day01-questions.md)

**Contents**

- [Lesson 1: What an agent loop is](#lesson-1-what-an-agent-loop-is)
- [Lesson 2: How Claude asks for a tool](#lesson-2-how-claude-asks-for-a-tool)
- [Lesson 3: The full loop](#lesson-3-the-full-loop)

## Lesson 1: What an agent loop is


### 1. The idea

An agent is Claude plus a small loop in your code: Claude decides what to do next, your code does it, and this repeats until Claude says it is finished.

### 2. The analogy

Imagine a smart manager who **can think but has no hands**. She can’t open files, check a database or look at the weather. She sits in an office with an assistant.

- You give the manager a job: “Is order 77120 late?”
- She thinks, then says: *“Assistant, look up order 77120 for me.”*
- The assistant (your Python code) looks it up and hands her the result.
- She reads it and either asks for something else, or says: *“Done. Yes, it’s 3 days late.”*

Claude is the manager. Your code is the assistant. **Claude never runs anything itself. It only asks.**

### 3. The picture

```mermaid
flowchart LR
    A["Your code sends<br/>the messages"] --> B["Claude replies"]
    B --> C{"stop_reason?"}
    C -- end_turn --> D["Show Claude's<br/>final answer"]
    C -- tool_use --> E["Your code runs the tool<br/>and adds the result to history"]
    E -- loop again --> A
```

Every reply from Claude comes with a label, `stop_reason`, that tells your code which way to go: run a tool and loop, or show the answer.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Agent** | Claude plus a loop that lets it take several steps on its own |
| **Tool** | A function in your code that Claude may ask you to run, such as `lookup_order` |
| **stop\_reason** | A label on every reply saying *why* Claude stopped writing |
| **tool\_use** | A `stop_reason` value: “I need you to run a tool” |
| **end\_turn** | A `stop_reason` value: “I’m finished, here is my answer” |
| **max\_tokens** | A `stop_reason` value: “I ran out of space and was cut off” |
| **Other values** | Rarer ones you'll meet later: `stop_sequence` (hit a stop string you set), `pause_turn` (a long server-side tool turn paused: send the reply back to continue it), `refusal` (Claude declined). Your loop should handle the ones it expects and stop loudly on any other |
| **Messages (history)** | The list of everything said so far. Claude has no memory, so you send the whole list every time |

### 5. Tiny code

You already saw `stop_reason` today, in your first test. This code shows two of its values. No tools yet; those come in Lesson 2.

```python
import anthropic

client = anthropic.Anthropic()  # reads your API key from the environment

def ask(question: str, max_tokens: int) -> None:
    response = client.messages.create(
        model="claude-haiku-5-5",    # small, cheap model for practice
        max_tokens=max_tokens,        # the most Claude may write
        messages=[{"role": "user", "content": question}],
    )
    print("stop_reason:", response.stop_reason)  # WHY Claude stopped
    print("answer:", response.content[0].text)   # WHAT Claude wrote
    print("-" * 40)

ask("Who are you? Answer in 3 sentences.", max_tokens=20)   # too little room
ask("Who are you? Answer in 3 sentences.", max_tokens=300)  # enough room
```

**What you should see:** the first call prints `max_tokens` and a sentence cut in half. The second prints `end_turn` and a complete answer. Same question, different `stop_reason`, and only one answer is safe to show a user.

**Try it:** save this as `exercise-1-support-agent/lesson1.py` and run it.

**Full runnable file:** [lesson01_stop_reason.py](code/lesson01_stop_reason.py) shows the whole program, ready to run, with the expected output at the top.

### 6. Exam tips

**Who decides the next step?** This is the main idea the exam tests in task 1.1.

- **Agent (model-driven):** Claude looks at what it has learned so far and *chooses* the next tool. If the order lookup shows a refund already exists, it can skip the refund step.
- **Fixed pipeline (pre-configured):** your code always runs step A, then B, then C, whatever happens.

Neither is wrong. Agents suit tasks where the next step depends on what you find. Fixed pipelines suit tasks whose steps never change.

### Next

Now answer the [Lesson 1 questions](day01-questions.md#lesson-1-questions).

## Lesson 2: How Claude asks for a tool


### 1. The idea

You describe your tools to Claude in plain words, Claude replies with a request naming a tool and its inputs, and you send back the result with the request’s ID attached.

### 2. The analogy

A restaurant. The **menu** lists each dish with a short description; that’s your tool list. The customer (Claude) never enters the kitchen. They write an **order slip**: “Dish: lookup\_order, details: order 77120, slip number #A7”. The kitchen (your code) cooks it and sends the plate back **with slip #A7 on it**, so the customer knows which order this is.

If the menu description is vague, the customer orders the wrong dish. That’s why tool descriptions matter so much on the exam.

### 3. The picture

One round trip, step by step:

1. **You send:** the question + the tool menu.
2. **Claude replies:** `stop_reason = tool_use`, plus an order slip: tool name, inputs and an ID.
3. **Your code:** runs the real Python function with those inputs.
4. **You send back:** Claude’s own reply + the result, tagged with the same ID.
5. **Claude replies:** `stop_reason = end_turn`, plus the final answer.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Tool definition** | The menu entry: a name, a description, and what inputs it takes |
| **input\_schema** | The list of inputs a tool needs and their types, written as JSON Schema |
| **tool\_use block** | Claude’s order slip inside its reply: tool name, inputs, ID |
| **tool\_use\_id** | The slip number. It links your result to Claude’s request |
| **tool\_result** | Your reply to the slip: the result, with the same ID |
| **Content blocks** | A reply is a list of pieces. One reply can hold a text block *and* a tool\_use block |

### 5. Tiny code

One round trip with one tool. Save as `exercise-1-support-agent/lesson2.py`.

```python
import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

# 1. The menu: Claude reads this description, never your Python code
tools = [{
    "name": "lookup_order",
    "description": (
        "Looks up ONE order by its order number. Use when the customer "
        "mentions an order. Returns the status and expected delivery date."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "order_id": {"type": "string", "description": "Order number, e.g. 77120"}
        },
        "required": ["order_id"],
    },
}]

# 2. The kitchen: the real function, with fake data for practice
def lookup_order(order_id: str) -> dict:
    orders = {"77120": {"status": "in transit", "expected": "2026-12-20"}}
    return orders.get(order_id, {"error": "order not found"})

messages = [{"role": "user", "content": "Is order 77120 late? Today is 2026-12-22."}]

# 3. First call
response = client.messages.create(
    model=MODEL, max_tokens=500, tools=tools, messages=messages
)
print("1st stop_reason:", response.stop_reason)

# 4. Only run a tool if Claude actually ASKED for one
if response.stop_reason != "tool_use":
    print("Claude answered without a tool:")
    print("".join(b.text for b in response.content if b.type == "text"))
    raise SystemExit

# 5. Read the order slip: WHICH tool Claude chose, and with WHAT inputs
slip = next(b for b in response.content if b.type == "tool_use")
print("Claude asked for:", slip.name, slip.input, "slip id:", slip.id)

# 6. Run the tool Claude named (only one tool on this menu, so check it)
if slip.name == "lookup_order":
    result = lookup_order(**slip.input)
else:
    result = {"error": f"Unknown tool: {slip.name}"}

# 7. Send back Claude's own reply, then the result with the SAME id
messages.append({"role": "assistant", "content": response.content})
messages.append({
    "role": "user",
    "content": [{
        "type": "tool_result",
        "tool_use_id": slip.id,          # the slip number
        "content": json.dumps(result),   # results are sent as text
    }],
})

# 8. Second call: Claude now has the data and can answer
final = client.messages.create(
    model=MODEL, max_tokens=500, tools=tools, messages=messages
)
print("2nd stop_reason:", final.stop_reason)  # expect: end_turn
print("".join(b.text for b in final.content if b.type == "text"))
```

**What you should see:** `tool_use`, then the slip (`lookup_order {'order_id': '77120'}` and an ID), then `end_turn` and an answer saying the order is 2 days late.

**Two lines people forget,** both in step 7:

- **Append Claude’s own reply first.** The history must show that Claude asked, before it shows your answer. Skip it and the API returns an error.
- **Use the exact same ID.** It’s how Claude matches each result to each request, which matters when it asks for several tools at once.

**Try breaking it (5 minutes):** change `slip.id` to `"abc"` and run it. Read the error. Then put it back. Seeing the error once makes the rule stick.

**Full runnable file:** [lesson02_tool_call.py](code/lesson02_tool_call.py) shows one complete tool call, start to finish.

### 6. Exam tips

**The description is the menu.** The exam’s Domain 2 (18%) builds on this: Claude picks tools by reading their descriptions. A minimal description like “Retrieves order details” leads to wrong choices between similar tools.

### Next

Now answer the [Lesson 2 questions](day01-questions.md#lesson-2-questions).

## Lesson 3: The full loop


### 1. The idea

Lesson 2 did one round trip by hand; the full loop repeats that round trip automatically, as many times as Claude needs, and stops only when `stop_reason` is `end_turn`.

### 2. The analogy

Back to the restaurant. A customer may order a starter, read it, then decide on a main course, then dessert. The waiter doesn’t decide when the meal is over. **The customer does**, by asking for the bill. Your loop is the waiter: it keeps serving while Claude orders, and stops only when Claude asks for the bill (`end_turn`).

### 3. The picture

The loop from Lesson 1, now in code terms:

1. Send `messages` + tools to Claude.
2. Add Claude’s reply to `messages`.
3. If `stop_reason` is `end_turn` → return the answer. **Done.**
4. If `stop_reason` is `tool_use` → run **every** tool Claude asked for, add **all** results to `messages` in one message, then go back to step 1.
5. Anything else (such as `max_tokens`) → handle it on purpose, never guess.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Iteration** | One trip round the loop: one call to Claude |
| **Parallel tool calls** | Claude asking for 2 or more tools in one reply. Run them all and return all results together |
| **Termination** | How the loop ends. The right way: `end_turn` |
| **Safety cap** | A maximum number of iterations, as a *backstop* against a bug. Never the main way to stop |
| **Anti-pattern** | A common approach that looks reasonable but is wrong. The exam’s wrong answers are often anti-patterns |

### 5. Tiny code

The Lesson 2 code, turned into a loop with two tools. Save as `exercise-1-support-agent/lesson3.py`.

```python
import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 10  # backstop against bugs, NOT the way the loop normally ends

tools = [
    {
        "name": "get_customer",
        "description": "Finds ONE customer by email. Use first, to identify who is asking. Returns customer ID and name.",
        "input_schema": {
            "type": "object",
            "properties": {"email": {"type": "string"}},
            "required": ["email"],
        },
    },
    {
        "name": "lookup_order",
        "description": "Looks up ONE order by order number. Returns status and expected delivery date.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]

# Fake backend
def get_customer(email: str) -> dict:
    return {"customer_id": "C-10482", "name": "Priya"} if email == "priya@example.com" else {"error": "not found"}

def lookup_order(order_id: str) -> dict:
    return {"status": "in transit", "expected": "2026-12-20"} if order_id == "77120" else {"error": "not found"}

TOOL_FUNCTIONS = {"get_customer": get_customer, "lookup_order": lookup_order}


def run_agent(question: str) -> str:
    messages = [{"role": "user", "content": question}]

    for turn in range(1, SAFETY_CAP + 1):
        response = client.messages.create(
            model=MODEL, max_tokens=500, tools=tools, messages=messages
        )
        print(f"turn {turn}: stop_reason = {response.stop_reason}")

        # Step 2: always keep Claude's reply in the history
        messages.append({"role": "assistant", "content": response.content})

        # Step 3: Claude says it's finished -> the ONLY normal exit
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")

        # Step 4: run EVERY tool Claude asked for in this reply
        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"   running {block.name}({block.input})")
                    output = TOOL_FUNCTIONS[block.name](**block.input)
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(output),
                    })
            messages.append({"role": "user", "content": results})  # all together
            continue

        # Step 5: anything else is unexpected -> stop loudly, don't guess
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")

    raise RuntimeError("Safety cap reached: the agent may be stuck in a loop")


print(run_agent("I'm priya@example.com. Is my order 77120 late? Today is 2026-12-22."))
```

**What you should see:** turn 1 is `tool_use`, perhaps running both tools at once. Turn 2 may be another `tool_use` or the `end_turn`. The last line is Claude’s answer. **You didn’t write any “call get\_customer, then lookup\_order” logic.** Claude decided the order itself; that’s what makes it an agent.

**Note the two endings:** `end_turn` returns an answer (normal). The safety cap *raises an error* (abnormal). That difference is the point of the cap.

**Full runnable file:** [lesson03_full_loop.py](code/lesson03_full_loop.py) shows the whole loop with both tools and the fake backend.

### 6. Exam tips

**Four anti-patterns the exam uses as wrong answers.** Each one looks sensible; each one breaks.

| Anti-pattern | Why it looks right | Why it’s wrong |
| --- | --- | --- |
| Stop when the reply contains text | “Claude wrote an answer, so it’s done” | Claude often writes text *and* asks for a tool in the same reply |
| Stop when the text says “done” or “final answer” | Easy to check | Parsing natural language is unreliable |
| Stop after N iterations | Prevents endless loops | Cuts off work that needed one more step. A cap is a backstop, not the rule |
| Forget to add tool results to `messages` | Saves tokens | Claude can’t see what it learned, so it repeats or guesses |

### Next

Now answer the [Lesson 3 questions](day01-questions.md#lesson-3-questions).

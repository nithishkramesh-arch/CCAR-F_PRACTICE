"""
Lesson 8 (full file, part B): Cleaning up tool results before Claude sees them

HOW THIS WORKS (plain language)
-------------------------------
The analogy: a translator at the kitchen hatch
  An old kitchen writes plates up in its own codes: "status 2", "1766188800".
  The waiter could pass that straight to the customer, who would have to guess.
  Instead a translator at the hatch turns every plate into plain words BEFORE it
  goes out: "shipped", "2025-12-20". normalise() is that translator.

The file in 3 parts
  1. A "legacy" lookup_order that returns awkward values:
       status 2           (a number code)
       expected 1766188800 (a Unix timestamp: seconds since 1970)
  2. normalise(result): makes a copy and fixes known formats:
       an int in "expected" -> converted to an ISO date like "2025-12-20"
       an int in "status"   -> looked up in STATUS_NAMES (2 -> "shipped")
     Doing it in ONE function means every tool result is cleaned the same way.
  3. The Lesson 3 loop, with one new line: output = normalise(raw), right after the
     tool runs and before the result is sent to Claude. The prints show "before"
     and "after" so you can see the change.

What happens when it runs
  Claude asks lookup_order(77120) -> raw {'status': 2, 'expected': 1766188800} ->
  normalise -> {'status': 'shipped', 'expected': '2025-12-20'} -> Claude answers
  "shipped, expected 20 December 2025" without guessing what the codes mean.

Remember for the exam
  Clean tool results in code before Claude sees them. Part A (the hook file) checks
  what goes INTO a tool; this file cleans what comes OUT. In the Agent SDK, the
  same cleaning job is done by a PostToolUse hook: see lesson08_normalise_sdk.py.

Run
  python lesson08_normalise_loop.py

Expected output (wording will vary)
     raw from backend: {'status': 2, 'expected': 1766188800}
     after normalise : {'status': 'shipped', 'expected': '2025-12-20'}
  turn 2: stop_reason = end_turn
  Order 77120 has shipped and is expected on 20 December 2025.

Cost: under a cent on Haiku 5.5.
"""

import json
from datetime import datetime, timezone

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 10

tools = [{
    "name": "lookup_order",
    "description": "Looks up ONE order by order number. Returns status and expected delivery date.",
    "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                     "required": ["order_id"]},
}]


# A legacy backend: numeric status codes and Unix timestamps
def lookup_order(order_id: str) -> dict:
    if order_id == "77120":
        return {"status": 2, "expected": 1766188800}  # 2 = shipped, timestamp = 2025-12-20
    return {"error": "Order not found."}


TOOL_FUNCTIONS = {"lookup_order": lookup_order}

# ---- NEW IN THIS LESSON: one place that cleans every tool result --------------------
STATUS_NAMES = {1: "processing", 2: "shipped", 3: "delivered"}


def normalise(result: dict) -> dict:
    clean = dict(result)                               # copy; don't change the original
    if isinstance(clean.get("expected"), int):         # Unix timestamp -> ISO date
        clean["expected"] = datetime.fromtimestamp(
            clean["expected"], tz=timezone.utc
        ).date().isoformat()
    if isinstance(clean.get("status"), int):           # numeric code -> word
        clean["status"] = STATUS_NAMES.get(clean["status"], "unknown")
    return clean
# ---- END NEW ---------------------------------------------------------------------


def run_agent(question: str) -> str:
    messages = [{"role": "user", "content": question}]
    for turn in range(1, SAFETY_CAP + 1):
        response = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
        print(f"turn {turn}: stop_reason = {response.stop_reason}")
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    function = TOOL_FUNCTIONS.get(block.name)
                    if function is None:
                        output = {"error": f"Unknown tool: {block.name}"}
                    else:
                        raw = function(**block.input)
                        print("   raw from backend:", raw)
                        output = normalise(raw)        # NEW IN THIS LESSON: clean before Claude sees it
                        print("   after normalise :", output)
                    results.append({"type": "tool_result", "tool_use_id": block.id,
                                    "content": json.dumps(output), "is_error": "error" in output})
            messages.append({"role": "user", "content": results})
            continue
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")
    raise RuntimeError("Safety cap reached")


if __name__ == "__main__":
    print(run_agent("When will order 77120 arrive?"))

"""
Lesson 8 (full file, part B): Cleaning up tool results before Claude sees them

What it shows
  Real systems return awkward formats: a Unix timestamp instead of a date, a number
  instead of a status word. normalise() turns them into clear values in ONE place,
  right after every tool runs, so Claude never has to guess what 1734652800 or 2 means.
  (In the Agent SDK the same job is done by a PostToolUse hook; this file uses the
  hand-built Messages API loop from Lesson 3 so you can see every step.)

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

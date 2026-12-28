"""
Lesson 28 (full file): Keeping key facts safe in long conversations

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  A long phone call with a support agent. Their memory of the chat gets hazy, so
  they keep a sticky note on the screen: order number, amount, date. Whatever
  they forget from the conversation, the sticky note keeps the exact numbers.

The file in 5 parts
  1. lookup_order(): a fake order system that returns 40+ fields.
  2. trim_order(): keeps only the 5 fields a return needs (RELEVANT_ORDER_FIELDS),
     so the conversation isn't filled with noise.
  3. remember() + build_system_prompt(): the sticky note. Exact amounts, dates and
     IDs go in a case-facts dict, one entry per order, and are put FIRST in the
     system prompt on every call. This block is never summarised.
  4. apply_window(): a sliding window that keeps only the last 2 customer turns
     (KEEP_TURNS), dropping older history, including old tool results.
  5. handle_message() / main(): the agent loop, run over a multi-turn conversation.

What happens when it runs
  By the last question the old tool results have dropped out of the window, but
  the answer still has the exact totals, because they're in the case facts.
  Remove the facts from build_system_prompt() and run again to see the difference.

Remember for the exam
  - Summaries lose exact numbers. Keep transactional facts in a separate block
    that's sent on every call.
  - Trim verbose tool output to what's relevant before it enters the context.
  - Put key facts at the start; material in the middle of a long input is easier
    to miss.

Run
  python lesson28_case_facts.py

Try
  You: What's the status of order 77120 and 77121?
  You: (chat about something else for a few turns)
  You: Remind me, what was the total on 77121 and can I return it?

Expected output (wording will vary)
     lookup_order 77120: 43 fields from the system -> 5 kept
     lookup_order 77121: 43 fields from the system -> 5 kept
  Agent: Order 77120 is in transit (expected 2026-12-20). Order 77121 was delivered...
  ...
  [system prompt now starts with]
  CASE FACTS (exact, authoritative):
  { "order 77120": {...}, "order 77121": {...} }

Cost: about a cent per message on Haiku 5.5.
"""

import json

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 8

tools = [{
    "name": "lookup_order",
    "description": "Looks up ONE order by its 5-digit number. Returns status, expected date, "
                   "total and whether it can be returned.",
    "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                     "required": ["order_id"]},
}]


def lookup_order(order_id: str) -> dict:
    """Fake order system: returns far more than any one question needs."""
    base = {
        "77120": {"status": "in transit", "expected": "2026-12-20", "total": 40.00, "return_eligible": True},
        "77121": {"status": "delivered", "expected": "2026-12-18", "total": 1249.50, "return_eligible": False},
    }.get(order_id)
    if base is None:
        return {"error": "Order not found."}
    noise = {f"internal_field_{i}": f"value {i}" for i in range(38)}   # warehouse codes, audit ids...
    return {"order_id": order_id, **base, **noise}


# ---- NEW IN THIS LESSON: trim, remember, and put the facts first ---------------------
case_facts: dict = {}   # exact facts, never summarised

RELEVANT_ORDER_FIELDS = ["order_id", "status", "expected", "total", "return_eligible"]


def trim_order(raw: dict) -> dict:
    """An order lookup returns 40+ fields; keep only what a return needs."""
    return {k: raw[k] for k in RELEVANT_ORDER_FIELDS if k in raw}


def remember(order: dict) -> None:
    case_facts[f"order {order['order_id']}"] = order   # one entry per issue


def build_system_prompt() -> str:
    # The case facts go FIRST, so they're never lost in the middle
    return (
        "CASE FACTS (exact, authoritative):\n"
        + json.dumps(case_facts, indent=2)
        + "\n\nYou are a support agent. Use the case facts above for amounts, dates and IDs."
    )
# ---- END NEW ---------------------------------------------------------------------


# ---- NEW IN THIS LESSON: a sliding window over the conversation ----------------------
KEEP_TURNS = 2   # keep only the last 2 customer turns (tiny, so you can see it working)


def apply_window(messages: list) -> list:
    """Drop the oldest turns, but only at the start of a customer turn (a plain-text user
    message), so a tool_use is never separated from its tool_result. The exact facts
    survive anyway, because they live in case_facts, not in the history."""
    starts = [i for i, m in enumerate(messages) if m["role"] == "user" and isinstance(m["content"], str)]
    if len(starts) <= KEEP_TURNS:
        return messages
    cut = starts[-KEEP_TURNS]
    print(f"   [window] dropping {cut} old messages; case facts keep the exact numbers")
    return messages[cut:]
# ---- END NEW ---------------------------------------------------------------------


def handle_message(messages: list, user_text: str) -> str:
    messages.append({"role": "user", "content": user_text})
    messages[:] = apply_window(messages)
    for _ in range(SAFETY_CAP):
        response = client.messages.create(model=MODEL, max_tokens=600,
                                          system=build_system_prompt(),   # NEW: rebuilt every call
                                          tools=tools, messages=messages)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    raw = lookup_order(**block.input)
                    if "error" in raw:
                        output = raw
                    else:
                        output = trim_order(raw)        # NEW: the trimmed version goes into the tool_result
                        remember(output)                # NEW: and into the case facts
                        print(f"   lookup_order {block.input['order_id']}: {len(raw)} fields "
                              f"from the system -> {len(output)} kept")
                    results.append({"type": "tool_result", "tool_use_id": block.id,
                                    "content": json.dumps(output), "is_error": "error" in output})
            messages.append({"role": "user", "content": results})
            continue
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")
    raise RuntimeError("Safety cap reached")


def main() -> None:
    messages: list = []
    print("Support chat. Type 'facts' to see the system prompt, 'quit' to exit.")
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() in {"quit", "exit"}:
            break
        if user_text.lower() == "facts":
            print(build_system_prompt())
            continue
        if user_text:
            print("Agent:", handle_message(messages, user_text))


if __name__ == "__main__":
    main()

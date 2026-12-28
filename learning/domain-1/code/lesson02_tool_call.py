"""
Lesson 2 (full file): How Claude asks for a tool — one tool call, start to finish

What it shows
  1. You describe a tool (the "menu"); Claude never sees your Python code.
  2. Claude replies with stop_reason "tool_use" and a tool_use block (the "order slip").
  3. YOUR code runs the tool and sends the result back with the SAME tool_use_id.
  4. Claude answers using the result (stop_reason "end_turn").

Run
  python lesson02_tool_call.py

Expected output (wording will vary)
  1st stop_reason: tool_use
  Claude asked for: lookup_order {'order_id': '77120'} slip id: toolu_...
  2nd stop_reason: end_turn
  Yes — order 77120 was expected on 2026-12-20 and is still in transit, so it's late.

Cost: a fraction of a cent on Haiku 5.5.
"""

import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

# ---- NEW IN THIS LESSON: the tool definition (the menu Claude reads) --------------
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


# The kitchen: the real function, with fake data for practice
def lookup_order(order_id: str) -> dict:
    orders = {"77120": {"status": "in transit", "expected": "2026-12-20"}}
    return orders.get(order_id, {"error": "order not found"})
# ---- END NEW ---------------------------------------------------------------------


def main() -> None:
    messages = [{"role": "user", "content": "Is order 77120 late? Today is 2026-12-22."}]

    # First call: Claude decides whether it needs the tool
    response = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
    print("1st stop_reason:", response.stop_reason)

    # ---- NEW IN THIS LESSON: only run a tool if Claude actually ASKED for one ----
    if response.stop_reason != "tool_use":
        print("Claude answered without a tool:")
        print("".join(b.text for b in response.content if b.type == "text"))
        return

    # Read the order slip: WHICH tool, WHAT inputs, and the slip's id
    slip = next(b for b in response.content if b.type == "tool_use")
    print("Claude asked for:", slip.name, slip.input, "slip id:", slip.id)

    # Run the tool Claude named (only one tool on this menu, but check anyway)
    if slip.name == "lookup_order":
        result = lookup_order(**slip.input)   # ** turns {"order_id": "77120"} into order_id="77120"
    else:
        result = {"error": f"Unknown tool: {slip.name}"}

    # Send back Claude's own reply, THEN the result with the SAME id
    messages.append({"role": "assistant", "content": response.content})
    messages.append({
        "role": "user",
        "content": [{
            "type": "tool_result",
            "tool_use_id": slip.id,          # must match the slip's id
            "content": json.dumps(result),   # results are sent as text
        }],
    })
    # ---- END NEW -----------------------------------------------------------------

    # Second call: Claude now has the data and can answer
    final = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
    print("2nd stop_reason:", final.stop_reason)  # expect: end_turn
    print("".join(b.text for b in final.content if b.type == "text"))


if __name__ == "__main__":
    main()

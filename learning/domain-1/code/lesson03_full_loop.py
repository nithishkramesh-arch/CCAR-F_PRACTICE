"""
Lesson 3 (full file): The full agent loop

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  Lesson 2 was ONE order at a restaurant. Real questions need several:
  "Who is this customer?" then "What about their order?". So the waiter keeps
  going back and forth between Claude and the kitchen until Claude says
  "I'm done". That back-and-forth is the agent loop.

The file in 4 parts
  1. Two tools on the menu (get_customer, lookup_order) and two fake kitchen functions.
  2. TOOL_FUNCTIONS: a dictionary from tool NAME to FUNCTION, so the loop can run
     whichever tool Claude names without a long if/else.
  3. run_agent(): a `for` loop. Each turn:
       a. call Claude with the whole history
       b. save Claude's reply in the history (always)
       c. "end_turn"  -> return the answer. This is the ONLY normal exit.
       d. "tool_use"  -> run EVERY tool Claude asked for in this reply, put ALL
                         the results in ONE user message, and loop again
       e. anything else -> stop with an error instead of guessing
  4. SAFETY_CAP = 10: if the loop goes round 10 times, something is broken, so stop.
     It's a seatbelt, not the way the loop is meant to end.

What happens when it runs
  Turn 1: Claude asks for get_customer AND lookup_order (maybe both at once).
          The loop runs both and sends both results back together.
  Turn 2: Claude has everything -> "end_turn" -> the answer is returned.

Remember for the exam
  - Stop on stop_reason == "end_turn", not on "the text looks finished" and not on
    the safety cap.
  - Several tool_use blocks in one reply = several tool_results in ONE message.

Run
  python lesson03_full_loop.py

Expected output (wording will vary)
  turn 1: stop_reason = tool_use
     running get_customer({'email': 'priya@example.com'})
     running lookup_order({'order_id': '77120'})     <- may come in turn 1 or turn 2
  turn 2: stop_reason = tool_use   (or end_turn)
  turn 3: stop_reason = end_turn
  Hi Priya — order 77120 was due on 2026-12-20 and is still in transit, so it's late...

Cost: about a cent on Haiku 5.5.
"""

import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 10  # backstop against bugs, NOT the way the loop normally ends

tools = [
    {
        "name": "get_customer",
        "description": "Finds ONE customer by email. Use first, to identify who is asking. "
                       "Returns customer ID and name.",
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


# Fake backend (stands in for your real systems)
def get_customer(email: str) -> dict:
    if email == "priya@example.com":
        return {"customer_id": "C-10482", "name": "Priya"}
    return {"error": "not found"}


def lookup_order(order_id: str) -> dict:
    if order_id == "77120":
        return {"status": "in transit", "expected": "2026-12-20"}
    return {"error": "not found"}


# Name -> function, so the loop can run whichever tool Claude names
TOOL_FUNCTIONS = {"get_customer": get_customer, "lookup_order": lookup_order}


# ---- NEW IN THIS LESSON: the loop --------------------------------------------------
def run_agent(question: str) -> str:
    messages = [{"role": "user", "content": question}]

    for turn in range(1, SAFETY_CAP + 1):
        response = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
        print(f"turn {turn}: stop_reason = {response.stop_reason}")

        # Step 2: always keep Claude's reply in the history
        messages.append({"role": "assistant", "content": response.content})

        # Step 3: Claude says it's finished -> the ONLY normal exit
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")

        # Step 4: run EVERY tool Claude asked for in this reply
        if response.stop_reason == "tool_use":
            results = []                                   # one list for ALL tool calls
            for block in response.content:
                if block.type == "tool_use":
                    print(f"   running {block.name}({block.input})")
                    function = TOOL_FUNCTIONS.get(block.name)
                    if function is None:                   # Claude named a tool we don't have
                        output = {"error": f"Unknown tool: {block.name}"}
                    else:
                        output = function(**block.input)
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,           # pairs this result with its request
                        "content": json.dumps(output),
                    })
            messages.append({"role": "user", "content": results})  # all together, one message
            continue

        # Step 5: anything else (e.g. max_tokens) is unexpected -> stop loudly, don't guess
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")

    raise RuntimeError("Safety cap reached: the agent may be stuck in a loop")
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    print(run_agent("I'm priya@example.com. Is my order 77120 late? Today is 2026-12-22."))

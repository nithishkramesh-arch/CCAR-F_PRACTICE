"""
Lesson 12 (full file): Tool errors that tell Claude what to do next

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  A shop assistant who only says "Sorry, can't" leaves you guessing. A good one
  says WHY: "the card machine is down, try in a minute" (try again), or "that's
  past the 30-day return window" (don't try again). Tool errors should do the same.

The file in 5 parts
  1. Two fake back-end functions. payments_api_refund() times out the FIRST time
     it's called, then works. orders_db_find() returns an empty list for unknown emails.
  2. tool_error(): builds the error CONTENT: errorCategory (validation, business,
     transient, permission), isRetryable, a message for Claude, and optionally a
     customer_message Claude can pass on.
  3. The two tools:
       process_refund -> bad ID: validation, NOT retryable (fix the ID first)
                         over 30 days: business, NOT retryable, with a friendly sentence
                         timeout: transient, retryable
       search_orders  -> no orders = SUCCESS with count 0. Empty is an answer, not an error.
  4. SYSTEM: tells Claude what the flag means: retry the same call once if true;
     never repeat it if false (fix the input, or explain to the customer).
  5. run_agent(): the Lesson 3 loop, with one new line: is_error is set ON the
     tool_result whenever the content is an error. The flag goes on the result;
     the details go in the content.

What happens when it runs
  1. Refund 77120: timeout (retryable) -> Claude retries -> refund done.
  2. Refund 77121: 45 days old (business) -> Claude explains, no retry.
  3. Search for nobody@example.com: count 0 -> "no orders found", not "something broke".

Remember for the exam
  - Generic "Operation failed" errors stop the agent making good decisions.
  - isRetryable true = the SAME call may work later (timeouts).
    false = don't repeat it as sent (bad input, business rules, permissions).
  - An empty result is a valid answer. Don't mark it as an error.

Run
  python lesson12_structured_errors.py

Expected output (wording will vary)
  ===== 1. Refund order 77120 (delivered 5 days ago, $40)
     process_refund -> {'errorCategory': 'transient', 'isRetryable': True, ...}
     process_refund -> {'refund_id': 'RF-77120', 'status': 'done'}
  Agent: Your $40 refund for order 77120 is done.
  ===== 2. Refund order 77121 (delivered 45 days ago, $60)
     process_refund -> {'errorCategory': 'business', 'isRetryable': False, ...}
  Agent: This order is past our 30-day refund window, so I can't refund it.
  ===== 3. What orders does nobody@example.com have?
     search_orders -> {'orders': [], 'count': 0}
  Agent: I couldn't find any orders for that email.

Cost: about a cent per scenario on Haiku 5.5.
"""

import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 8

tools = [
    {
        "name": "process_refund",
        "description": "Refunds ONE order. Needs the order number (digits), the amount, and how many "
                       "days ago it was delivered. Returns a refund_id, or a structured error.",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string", "description": "Digits only, e.g. 77120"},
                "amount": {"type": "number"},
                "days_since_delivery": {"type": "integer"},
            },
            "required": ["order_id", "amount", "days_since_delivery"],
        },
    },
    {
        "name": "search_orders",
        "description": "Finds every order for ONE customer email. Returns a list and a count "
                       "(count 0 means the customer has no orders).",
        "input_schema": {"type": "object", "properties": {"email": {"type": "string"}},
                         "required": ["email"]},
    },
]

# ---- Fake backend: the payments API times out on its FIRST call only -----------------
_calls = {"payments": 0}


def payments_api_refund(order_id: str, amount: float) -> str:
    _calls["payments"] += 1
    if _calls["payments"] == 1:
        raise TimeoutError("payments service did not answer in 5s")
    return f"RF-{order_id}"


def orders_db_find(email: str) -> list:
    return [{"order_id": "77120"}] if email == "priya@example.com" else []


# ---- NEW IN THIS LESSON: structured errors ------------------------------------------
def tool_error(category: str, retryable: bool, message: str, **extra) -> dict:
    """The CONTENT of a structured error. The failure FLAG goes on the tool_result (is_error)."""
    return {"errorCategory": category, "isRetryable": retryable,
            "message": message, **extra}


def process_refund(order_id: str, amount: float, days_since_delivery: int) -> dict:
    if not order_id.isdigit():
        return tool_error("validation", False, "Order ID must be digits only, e.g. 77120. Fix the ID and call again.")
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
    orders = orders_db_find(email)                     # a successful query
    return {"orders": orders, "count": len(orders)}    # count 0 is NOT an error
# ---- END NEW ---------------------------------------------------------------------


TOOL_FUNCTIONS = {"process_refund": process_refund, "search_orders": search_orders}
SYSTEM = ("You are a support agent. When a tool returns isRetryable true, you may retry the same call once. "
          "When isRetryable is false, never repeat the same call. For a validation error, fix the input "
          "or ask the customer, then make a new call. Otherwise explain to the customer, "
          "using customer_message if given.")


def run_agent(question: str) -> str:
    messages = [{"role": "user", "content": question}]
    for _ in range(SAFETY_CAP):
        response = client.messages.create(model=MODEL, max_tokens=500, system=SYSTEM,
                                          tools=tools, messages=messages)
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    function = TOOL_FUNCTIONS.get(block.name)
                    result = function(**block.input) if function else tool_error(
                        "validation", False, f"Unknown tool: {block.name}")
                    print(f"   {block.name} -> {result}")
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result),
                        "is_error": "errorCategory" in result,      # NEW: the flag, on the result itself
                    })
            messages.append({"role": "user", "content": results})
            continue
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")
    raise RuntimeError("Safety cap reached")


if __name__ == "__main__":
    for q in ["Refund order 77120 (delivered 5 days ago, $40)",
              "Refund order 77121 (delivered 45 days ago, $60)",
              "What orders does nobody@example.com have?"]:
        print(f"===== {q}")
        print("Agent:", run_agent(q))

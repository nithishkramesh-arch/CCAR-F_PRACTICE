"""
Lesson 6 (full file): Rules that must never break — a GATE in code

What it shows
  The rule: nobody may look up an order or get a refund until the customer is verified.
  A prompt can only ASK Claude to follow that rule. The gate ENFORCES it: the protected
  tools simply don't run until verification has happened, and the refusal goes back to
  Claude as a tool_result with "is_error": True so it can recover (ask for the email).

Run
  python lesson06_gate.py

Try
  You: Refund order 77120        -> GATE: blocked process_refund; Claude asks for your email
  You: priya@example.com         -> GATE: opened for C-10482; the refund goes through
  You: quit                      -> exit

Expected output (wording will vary)
     turn 1: stop_reason = tool_use
     Claude asks for process_refund({'order_id': '77120'})
     GATE: blocked process_refund, customer not verified
     turn 2: stop_reason = end_turn
  Agent: I'd be happy to help. Could you share the email on your account first?

Cost: about a cent per message on Haiku 5.5.
"""

import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 10  # backstop against bugs, NOT the way the loop normally ends


# ---------------------------------------------------------------------------
# 1. Tool definitions: what Claude sees
# ---------------------------------------------------------------------------
tools = [
    {
        "name": "get_customer",
        "description": "Verifies ONE customer by email. Use first, before any order or refund tool. "
                       "Returns customer_id and name, or an error if not found.",
        "input_schema": {
            "type": "object",
            "properties": {"email": {"type": "string"}},
            "required": ["email"],
        },
    },
    {
        "name": "lookup_order",
        "description": "Looks up ONE order by order number. Needs a verified customer. "
                       "Returns status and expected delivery date.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
    {
        "name": "process_refund",
        "description": "Refunds ONE order by order number. Needs a verified customer. "
                       "Returns a refund reference.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]


# ---------------------------------------------------------------------------
# 2. Fake backend: stands in for your real systems
# ---------------------------------------------------------------------------
def get_customer(email: str) -> dict:
    if email == "priya@example.com":
        return {"customer_id": "C-10482", "name": "Priya"}
    return {"error": "No customer with that email."}


def lookup_order(order_id: str) -> dict:
    if order_id == "77120":
        return {"status": "in transit", "expected": "2026-12-20"}
    return {"error": "Order not found."}


def process_refund(order_id: str) -> dict:
    return {"refund_reference": f"R-{order_id}", "status": "refund started"}


TOOL_FUNCTIONS = {
    "get_customer": get_customer,
    "lookup_order": lookup_order,
    "process_refund": process_refund,
}


# ---------------------------------------------------------------------------
# 3. ---- NEW IN THIS LESSON: the session + THE GATE ----
#    One SupportSession per customer conversation. It remembers whether this
#    customer has been verified, and refuses protected tools until they are.
# ---------------------------------------------------------------------------
class SupportSession:
    PROTECTED = {"lookup_order", "process_refund"}  # need a verified customer first

    def __init__(self):
        self.verified_customer_id: str | None = None  # None = nobody verified yet

    def run_tool(self, name: str, args: dict) -> tuple[dict, bool]:
        """Runs one tool. Returns (result, is_error)."""

        # THE GATE: a protected tool + nobody verified -> refuse, don't run it
        if name in self.PROTECTED and self.verified_customer_id is None:
            print(f"   GATE: blocked {name}, customer not verified")
            return {
                "error": "Customer not verified.",
                "what_to_do": "Ask the customer for their email, call get_customer, then retry.",
            }, True

        # Verification: if it succeeds, remember the customer, which opens the gate
        if name == "get_customer":
            customer = get_customer(**args)
            if "customer_id" in customer:
                self.verified_customer_id = customer["customer_id"]
                print(f"   GATE: opened for {self.verified_customer_id}")
                return customer, False
            return customer, True  # not found counts as an error

        # Any other tool: run it normally
        result = TOOL_FUNCTIONS[name](**args)
        return result, "error" in result
# ---- END NEW (one more new line below: "is_error" in the tool_result) ----


# ---------------------------------------------------------------------------
# 4. The agent loop (Lesson 3), now calling session.run_tool
#    It handles ONE customer message and returns Claude's reply.
# ---------------------------------------------------------------------------
def handle_message(session: SupportSession, messages: list, user_text: str) -> str:
    messages.append({"role": "user", "content": user_text})

    for turn in range(1, SAFETY_CAP + 1):
        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            system="You are a polite support agent for an online shop.",
            tools=tools,
            messages=messages,
        )
        print(f"   turn {turn}: stop_reason = {response.stop_reason}")
        messages.append({"role": "assistant", "content": response.content})

        # Claude has finished its reply to the customer
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")

        # Claude wants tools: run EVERY one through the gate
        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"   Claude asks for {block.name}({block.input})")
                    output, is_error = session.run_tool(block.name, block.input)
                    results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(output),
                        "is_error": is_error,  # NEW IN THIS LESSON: tells Claude this call failed or was refused
                    })
            messages.append({"role": "user", "content": results})
            continue

        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")

    raise RuntimeError("Safety cap reached: the agent may be stuck in a loop")


# ---------------------------------------------------------------------------
# 5. A simple chat: you play the customer
# ---------------------------------------------------------------------------
def main() -> None:
    session = SupportSession()  # new conversation = nobody verified
    messages: list = []         # the whole conversation history

    print("Support chat. Type 'quit' to exit.")
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() in {"quit", "exit"}:
            break
        if not user_text:
            continue
        reply = handle_message(session, messages, user_text)
        print(f"Agent: {reply}")


if __name__ == "__main__":
    main()

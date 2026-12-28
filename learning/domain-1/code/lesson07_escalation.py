"""
Lesson 7 (full file): Several problems at once, and handing over to a human

HOW THIS WORKS (plain language)
-------------------------------
The analogy: a shift handover
  A nurse going off shift doesn't say "see you, the patient is fine". She fills in
  a handover form: problems, what was done, what's next. The next nurse wasn't in
  the room, so the form is ALL she has. escalate_to_human is that form.

The file is Lesson 6 plus 3 new things
  1. SYSTEM prompt: "list each problem separately, investigate every one, resolve
     them all in one reply; if you can't, escalate ONCE with every open issue".
     This stops Claude answering problem 1 and forgetting problems 2 and 3.
  2. escalate_tool: the handover form. Its input_schema marks customer_id, issues,
     actions_taken, recommended_action and reason_for_escalation as REQUIRED, so
     Claude is strongly guided to fill the whole form, and "strict": True makes the API
     enforce it.
  3. A refund limit IN CODE: process_refund refuses anything over $500 and says
     "call escalate_to_human". The rule lives in the function, so no prompt
     wording can get around it.
  The rest (gate, loop, chat) is the same as Lesson 6. escalate_to_human is also
  protected, because the human needs to know WHO the customer is.

What happens when it runs (one message, three problems)
  get_customer -> gate opens
  lookup_order(77120) -> it's late
  process_refund(77121, $650) -> refused: over $500
  escalate_to_human(all three issues, what was done, what to do) -> ticket printed
  Claude replies to the customer about ALL three problems.

Remember for the exam
  A hand-off summary must stand on its own: the human can't see the conversation.
  Required schema fields, enforced with "strict": True, are how you make sure it's complete.

Run
  python lesson07_escalation.py

Try (one message, three problems)
  You: I'm priya@example.com. Order 77120 is late, order 77121 arrived broken and I want
       my $650 back, and please change my delivery address to 12 Lake Road.

Expected output (wording will vary)
     Claude asks for get_customer(...)            -> GATE: opened for C-10482
     Claude asks for lookup_order({'order_id': '77120'})
     Claude asks for process_refund({'order_id': '77121', 'amount': 650})
        -> refused: over the $500 limit
     Claude asks for escalate_to_human({... all three issues, actions taken ...})
     ===== HAND-OFF TICKET (what the human sees) =====
     { "customer_id": "C-10482", "issues": [...3 items...], ... }
  Agent: Here's where each of your three requests stands: ...

Cost: about 1–2 cents per message on Haiku 5.5.
"""

import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 10
REFUND_LIMIT = 500  # dollars; above this a human must approve

# ---- NEW IN THIS LESSON: the multi-issue system prompt ----------------------------
SYSTEM = (
    "You are a polite support agent for an online shop. "
    "If a customer raises more than one problem, list each one separately, "
    "investigate every one, and resolve all of them in a single reply. "
    "If you cannot resolve a problem yourself, call escalate_to_human ONCE with every "
    "open issue in the summary, then tell the customer what happens next."
)

escalate_tool = {
    "name": "escalate_to_human",
    "strict": True,   # NEW: the API enforces the required fields
    "description": (
        "Hands the case to a human agent. The human CANNOT see this conversation, "
        "so the summary must contain everything they need to act immediately."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "customer_id": {"type": "string"},
            "issues": {
                "type": "array",
                "description": "Every separate problem the customer raised",
                "items": {"type": "string"},
            },
            "root_cause": {"type": "string", "description": "Why it happened, if found"},
            "amount": {"type": "number", "description": "Money involved, if any"},
            "actions_taken": {"type": "array", "items": {"type": "string"}},
            "recommended_action": {"type": "string"},
            "reason_for_escalation": {"type": "string"},
        },
        "required": ["customer_id", "issues", "actions_taken",
                     "recommended_action", "reason_for_escalation"],
        "additionalProperties": False,   # strict schemas list every allowed field
    },
}
# ---- END NEW ---------------------------------------------------------------------

tools = [
    {
        "name": "get_customer",
        "description": "Verifies ONE customer by email. Use first, before any order or refund tool. "
                       "Returns customer_id and name, or an error if not found.",
        "input_schema": {"type": "object", "properties": {"email": {"type": "string"}},
                         "required": ["email"]},
    },
    {
        "name": "lookup_order",
        "description": "Looks up ONE order by order number. Needs a verified customer. "
                       "Returns status, expected delivery date and price.",
        "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                         "required": ["order_id"]},
    },
    {
        "name": "process_refund",
        "description": f"Refunds ONE order. Needs a verified customer. Refunds over ${REFUND_LIMIT} "
                       "are refused and must be escalated. Returns a refund reference.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"},
                           "amount": {"type": "number", "description": "Refund amount in dollars"}},
            "required": ["order_id", "amount"],
        },
    },
    escalate_tool,  # NEW IN THIS LESSON
]


# Fake backend
def get_customer(email: str) -> dict:
    if email == "priya@example.com":
        return {"customer_id": "C-10482", "name": "Priya"}
    return {"error": "No customer with that email."}


ORDERS = {
    "77120": {"status": "in transit", "expected": "2026-12-20", "price": 40},
    "77121": {"status": "delivered", "expected": "2026-12-18", "price": 650},
}


def lookup_order(order_id: str) -> dict:
    return ORDERS.get(order_id, {"error": "Order not found."})


def process_refund(order_id: str, amount: float) -> dict:
    # ---- NEW IN THIS LESSON: the limit is enforced in CODE, not just in the prompt ----
    if amount > REFUND_LIMIT:
        return {"error": f"Refunds over ${REFUND_LIMIT} need a human.",
                "what_to_do": "Call escalate_to_human with a full hand-off summary."}
    return {"refund_reference": f"R-{order_id}", "status": "refund started", "amount": amount}


def escalate_to_human(**ticket) -> dict:
    # ---- NEW IN THIS LESSON: in real life this creates a ticket in your helpdesk ----
    print("\n   ===== HAND-OFF TICKET (what the human sees) =====")
    print("   " + json.dumps(ticket, indent=2).replace("\n", "\n   "))
    return {"ticket_id": "T-5001", "status": "queued for a human agent"}


TOOL_FUNCTIONS = {
    "get_customer": get_customer,
    "lookup_order": lookup_order,
    "process_refund": process_refund,
    "escalate_to_human": escalate_to_human,
}


class SupportSession:
    """Same gate as Lesson 6; escalation is protected too (we need to know WHO it is)."""
    PROTECTED = {"lookup_order", "process_refund", "escalate_to_human"}

    def __init__(self):
        self.verified_customer_id: str | None = None

    def run_tool(self, name: str, args: dict) -> tuple[dict, bool]:
        if name not in TOOL_FUNCTIONS:
            return {"error": f"Unknown tool: {name}"}, True
        if name in self.PROTECTED and self.verified_customer_id is None:
            print(f"   GATE: blocked {name}, customer not verified")
            return {"error": "Customer not verified.",
                    "what_to_do": "Ask the customer for their email, call get_customer, then retry."}, True
        if name == "get_customer":
            customer = get_customer(**args)
            if "customer_id" in customer:
                self.verified_customer_id = customer["customer_id"]
                print(f"   GATE: opened for {self.verified_customer_id}")
                return customer, False
            return customer, True
        result = TOOL_FUNCTIONS[name](**args)
        if "error" in result:
            print(f"      -> refused: {result['error']}")
        return result, "error" in result


def handle_message(session: SupportSession, messages: list, user_text: str) -> str:
    messages.append({"role": "user", "content": user_text})
    for turn in range(1, SAFETY_CAP + 1):
        response = client.messages.create(model=MODEL, max_tokens=1024, system=SYSTEM,
                                          tools=tools, messages=messages)
        print(f"   turn {turn}: stop_reason = {response.stop_reason}")
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason == "end_turn":
            return "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason == "tool_use":
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"   Claude asks for {block.name}({block.input})")
                    output, is_error = session.run_tool(block.name, block.input)
                    results.append({"type": "tool_result", "tool_use_id": block.id,
                                    "content": json.dumps(output), "is_error": is_error})
            messages.append({"role": "user", "content": results})
            continue
        raise RuntimeError(f"Unexpected stop_reason: {response.stop_reason}")
    raise RuntimeError("Safety cap reached: the agent may be stuck in a loop")


def main() -> None:
    session, messages = SupportSession(), []
    print("Support chat. Type 'quit' to exit.")
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() in {"quit", "exit"}:
            break
        if user_text:
            print(f"Agent: {handle_message(session, messages, user_text)}")


if __name__ == "__main__":
    main()

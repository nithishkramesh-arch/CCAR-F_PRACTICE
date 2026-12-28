"""
Lesson 29 (full file): When to escalate, and what to do when it's unclear

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  A new support hire gets a one-page guide: "Fix it yourself if policy covers it.
  Hand it to a manager if the customer asks for one, if policy is silent, or if
  they want an exception. If you're not sure who the customer is, ask." Plus a few
  real examples. That page is the system prompt in this file.

The file in 3 parts
  1. SYSTEM: the escalation criteria plus few-shot examples showing when to resolve,
     escalate or ask.
  2. tools + run_tool(): fake tools (look up the customer or order, process a
     replacement, escalate to a human).
  3. handle() runs one message through the agent loop and returns the tools used and
     the final reply; outcome() labels it RESOLVED, ESCALATED or ASKED.

What happens when it runs
  Six test messages:
    1. upset but within policy   -> RESOLVE (don't escalate just because of tone)
    2. asks for a human          -> ESCALATE straight away, no investigating first
    3. policy says nothing       -> ESCALATE
    4. two customers match       -> ASK for the order number, never guess
    5. routine question          -> RESOLVE
    6. wants an exception        -> ESCALATE (exceptions are a person's decision)

Remember for the exam
  - Escalate on: explicit request, policy gap or exception, no progress.
  - Sentiment and self-rated confidence are unreliable escalation signals.
  - Several matches -> ask for an identifier; don't pick by heuristic.

Run
  python lesson29_escalation_criteria.py

Expected output (wording will vary)
  1. "I'm arjun@example.com. This app is useless. Replace my cracked phone case, I sent a photo."
     tools: get_customer, process_replacement -> RESOLVED
  2. "I want to talk to a real person."
     tools: escalate_to_human             -> ESCALATED
  3. "I'm arjun@example.com. ShopMart sells this for less. Match their price."
     tools: escalate_to_human             -> ESCALATED
  4. "I'm Priya, where is my order?"
     tools: get_customer                  -> ASKED: Which order number ... ?
  5. "What's your returns window?"
     tools: (none)                        -> RESOLVED
  6. "I'm arjun@example.com. I bought headphones 45 days ago. I know it's 30 days, but please take them back."
     tools: escalate_to_human             -> ESCALATED

Cost: about 1–2 cents on Haiku 5.5.
"""

import json

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 6

# ---- NEW IN THIS LESSON: explicit criteria + examples -------------------------------
SYSTEM = """Escalate to a human ONLY when:
1. The customer explicitly asks for a human: escalate immediately, don't investigate first.
2. Policy doesn't clearly cover the request (it's silent or ambiguous), or the customer
   asks for an EXCEPTION to a rule the policy does cover (e.g. a return on day 45 of 30).
3. You cannot make meaningful progress.
Do NOT escalate just because the customer is upset, or because you feel unsure.

Example: "Your app is useless. Just replace the cracked screen I sent a photo of."
-> Resolve: a standard damage replacement with evidence is within policy.
   Acknowledge the frustration, then process it.

Example: "Get me a real person, now."
-> Escalate immediately with a hand-off summary.

Example: "Competitor X sells this cheaper. Match their price."
-> Escalate: our policy covers price drops on our own site and says nothing about
   competitors' prices.

Example: "I know it's been 45 days, but please take this back."
-> Escalate: this is a request for an exception to the 30-day rule. Don't refuse it
   yourself and don't grant it yourself.

If get_customer returns more than one match, ask for the order number or phone
number. Never choose between matches yourself.

POLICY: 30-day returns. Damaged items with photo evidence are replaced free.
We adjust the price if our own site lowers it within 14 days.
The customer has not signed in: identify them with get_customer before any order action.
"""
# ---- END NEW ---------------------------------------------------------------------

tools = [
    {"name": "get_customer", "description": "Finds customers by name, email or phone. May return several matches.",
     "input_schema": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
    {"name": "lookup_order", "description": "Looks up the orders of ONE identified customer by customer_id.",
     "input_schema": {"type": "object", "properties": {"customer_id": {"type": "string"}}, "required": ["customer_id"]}},
    {"name": "process_replacement", "description": "Sends a free replacement for a damaged item. Needs photo evidence.",
     "input_schema": {"type": "object", "properties": {"item": {"type": "string"}}, "required": ["item"]}},
    {"name": "escalate_to_human",
     "description": "Hands the case to a human, who CANNOT see this conversation. Include the issue, "
                    "what was done and why you are escalating.",
     "input_schema": {"type": "object", "properties": {
         "summary": {"type": "string"}, "reason_for_escalation": {"type": "string"}},
         "required": ["summary", "reason_for_escalation"]}},
]


def run_tool(name: str, args: dict) -> dict:
    if name == "get_customer":
        if "priya" in args["query"].lower():
            return {"matches": [{"customer_id": "C-10482", "name": "Priya R", "city": "Chennai"},
                                {"customer_id": "C-20977", "name": "Priya S", "city": "Pune"}]}
        return {"matches": [{"customer_id": "C-10482", "name": args["query"]}]}
    if name == "lookup_order":
        return {"orders": [{"order_id": "77120", "status": "in transit"}]}
    if name == "process_replacement":
        return {"replacement_order": "R-5530", "status": "shipping today"}
    if name == "escalate_to_human":
        return {"ticket_id": "T-7001", "status": "queued"}
    return {"error": f"Unknown tool: {name}"}


def handle(message: str) -> tuple[list[str], str]:
    """Returns (tools Claude used, Claude's final reply)."""
    messages, used = [{"role": "user", "content": message}], []
    for _ in range(SAFETY_CAP):
        r = client.messages.create(model=MODEL, max_tokens=600, system=SYSTEM, tools=tools, messages=messages)
        messages.append({"role": "assistant", "content": r.content})
        if r.stop_reason == "end_turn":
            return used, "".join(b.text for b in r.content if b.type == "text")
        if r.stop_reason != "tool_use":
            raise RuntimeError(f"Unexpected stop_reason: {r.stop_reason}")
        results = []
        for b in r.content:
            if b.type == "tool_use":
                used.append(b.name)
                results.append({"type": "tool_result", "tool_use_id": b.id,
                                "content": json.dumps(run_tool(b.name, b.input))})
        messages.append({"role": "user", "content": results})
    raise RuntimeError("Safety cap reached")


def outcome(used: list[str], reply: str) -> str:
    if "escalate_to_human" in used:
        return "ESCALATED"
    # ASKED = it looked the customer up, found several matches, and did nothing else yet
    if used and used[-1] == "get_customer" and "lookup_order" not in used:
        return "ASKED: " + reply.strip().splitlines()[-1][:70]
    if not used and reply.strip().endswith("?"):
        return "ASKED (no tools): " + reply.strip().splitlines()[-1][:60]
    return "RESOLVED"


if __name__ == "__main__":
    tests = [
        "I'm arjun@example.com. This app is useless. Replace my cracked phone case, I sent a photo.",
        "I want to talk to a real person.",
        "I'm arjun@example.com. ShopMart sells this for less. Match their price.",
        "I'm Priya, where is my order?",
        "What's your returns window?",
        "I'm arjun@example.com. I bought headphones 45 days ago. I know it's 30 days, but please take them back.",
    ]
    for i, msg in enumerate(tests, 1):
        used, reply = handle(msg)
        print(f'{i}. "{msg}"\n   tools: {", ".join(used) or "(none)":30} -> {outcome(used, reply)}')

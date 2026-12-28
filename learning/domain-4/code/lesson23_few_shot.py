"""
Lesson 23 (full file): Few-shot examples

What it shows
  1. ROUTING: a system prompt with 3 worked examples. Each says what to choose, WHY,
     and why NOT the alternative. Message 4 looks like none of the examples; the
     reasoning in the examples is what lets Claude handle it.
  2. EXTRACTION: few-shot examples for documents that cite authors in different ways,
     including one with no author at all (-> null, don't invent one).

Run
  python lesson23_few_shot.py

Expected output (wording will vary)
  ----- routing -----
  "Is 77120 coming today?"                          -> lookup_order
  "I can't log in since changing my email"          -> get_customer
  "I'm sam@example.com, cancel order 77125 please"  -> get_customer   (verify first)
  "My parcel and my account are both a mess"        -> get_customer   (account first)
  ----- extraction -----
  inline citations   -> {"authors": ["Mehta"], "year": 2025}
  bibliography       -> {"authors": ["Mehta", "Iyer"], "year": 2023}
  no author          -> {"authors": null, "year": 2025}

Cost: about a cent on Haiku 5.5.
"""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

tools = [
    {"name": "get_customer", "description": "Finds ONE customer by email or phone. Returns their profile.",
     "input_schema": {"type": "object", "properties": {"email_or_phone": {"type": "string"}},
                      "required": ["email_or_phone"]}},
    {"name": "lookup_order", "description": "Looks up ONE order by its 5-digit number.",
     "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                      "required": ["order_id"]}},
]

# ---- NEW IN THIS LESSON: few-shot examples that show the reasoning -------------------
SYSTEM = """You route customer messages to tools.

Example 1
Message: "Where's my order 77120?"
Choice: lookup_order
Why: An order number is given, and the question is about that order's status.
Not get_customer: we don't need the customer's profile to answer.

Example 2
Message: "I changed my email last week and now I can't see my orders."
Choice: get_customer
Why: The problem is with the account itself, not one order.
Not lookup_order: no order number, and the account issue must be solved first.

Example 3
Message: "Refund the blue shoes, I'm priya@example.com"
Choice: get_customer first, then lookup_order
Why: Refunds need a verified customer before any order operation.
"""

EXTRACTION_PROMPT = """Extract the authors' surnames and the publication year as JSON:
{"authors": [...] or null, "year": number or null}. Reply with the JSON only.

Example A: a paper with inline citations "(Rao, 2024)" -> {"authors": ["Rao"], "year": 2024}
Example B: a paper with a numbered bibliography "[3] Rao, S. (2024)" -> same output
Example C: "Annual market review. Internal use only. Published 2024." -> {"authors": null, "year": 2024}   (no author: don't invent one)

Document:
"""
# ---- END NEW ---------------------------------------------------------------------


def route(message: str) -> str:
    r = client.messages.create(model=MODEL, max_tokens=300, system=SYSTEM, tools=tools,
                               tool_choice={"type": "any"},      # must pick a tool
                               messages=[{"role": "user", "content": message}])
    return next(b.name for b in r.content if b.type == "tool_use")


def extract(document: str) -> str:
    r = client.messages.create(model=MODEL, max_tokens=200,
                               messages=[{"role": "user", "content": EXTRACTION_PROMPT + document}])
    return "".join(b.text for b in r.content if b.type == "text").strip()


if __name__ == "__main__":
    print("----- routing -----")
    for msg in ["Is 77120 coming today?",
                "I can't log in since changing my email",
                "I'm sam@example.com, cancel order 77125 please",
                "My parcel and my account are both a mess"]:     # #4: like none of the examples
        print(f"{msg!r:52} -> {route(msg)}")

    print("----- extraction -----")
    docs = {
        "inline citations": "Studios adopted AI dubbing quickly (Mehta, 2025), mainly for regional languages.",
        "bibliography": "Results agree with earlier work [1].\nReferences\n[1] Mehta, A., Iyer, K. (2023).",
        "no author": "Industry Outlook. Prepared for internal circulation. Published March 2025.",
    }
    for label, doc in docs.items():
        print(f"{label:18} -> {extract(doc)}")

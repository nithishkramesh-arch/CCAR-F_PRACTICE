"""
Lesson 11 (full file): Writing tool descriptions Claude can't misread

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  Two receptionists get the same visitors. One has a phone list that just says
  "Customer desk" and "Order desk". The other's list says "Customer desk: give
  them an email or phone, never an order number". The second one sends people
  to the right desk. Claude is the receptionist; tool descriptions are the list.

The file in 4 parts
  1. weak_tools: two tools with one-line descriptions and the same input name, "id".
  2. strong_tools: the same two tools, but each description says what it's for,
     what input it takes (with an example), what it returns, and when NOT to use it.
  3. which_tool(): asks Claude ONE question with tool_choice "any", so Claude must
     pick a tool. We only print which tool and input it chose. Nothing runs.
  4. main(): sends the same questions to both sets and prints the picks side by side.

What happens when it runs
  With the weak set, an order number often goes to get_customer, because both
  tools look alike. With the strong set, Claude picks the right tool and the
  right input field.

Remember for the exam
  - Claude chooses tools from their descriptions. A vague description is the
    first thing to fix when it picks the wrong tool.
  - Good description = purpose + input format + example + output + boundary.
  - This file uses Haiku 5.5, which accepts tool_choice "any". Sonnet, Opus,
    Fable and Mythos 5.5/5.6 reject forced and "any" (Lesson 13).

Run
  python lesson11_tool_descriptions.py

Expected output (exact picks vary; the weak set is the one that goes wrong)
  Q: Check my order #12345
     weak   -> get_customer {'id': '12345'}         <- wrong tool
     strong -> lookup_order {'order_id': '12345'}
  Q: I'm priya@example.com, who am I registered as?
     weak   -> get_customer {'id': 'priya@example.com'}
     strong -> get_customer {'email_or_phone': 'priya@example.com'}

Cost: under a cent per question on Haiku 5.5 (only the first call is made; no tools run).
"""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

# ---- NEW IN THIS LESSON: weak vs strong descriptions ---------------------------------
# WEAK: Claude can't tell these apart
weak_tools = [
    {"name": "get_customer", "description": "Retrieves customer information",
     "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}},
    {"name": "lookup_order", "description": "Retrieves order details",
     "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}, "required": ["id"]}},
]

# STRONG: purpose, input format, example, output, and a boundary for each
strong_tools = [
    {
        "name": "get_customer",
        "description": (
            "Finds ONE customer by email address or phone number. "
            "Use this FIRST to identify who is asking. "
            "Example: 'I'm priya@example.com'. Returns customer_id, name, verified status. "
            "Do NOT use for order numbers; use lookup_order for those."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "email_or_phone": {"type": "string", "description": "e.g. priya@example.com or +91 98765 43210"}
            },
            "required": ["email_or_phone"],
        },
    },
    {
        "name": "lookup_order",
        "description": (
            "Looks up ONE order by its 5-digit order number, e.g. 77120. "
            "Use when the customer mentions an order. Returns status, items and expected delivery date. "
            "Do NOT use to find a customer; use get_customer for emails or phone numbers."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "5 digits, e.g. 77120"}},
            "required": ["order_id"],
        },
    },
]
# ---- END NEW ---------------------------------------------------------------------


def which_tool(tools: list, question: str) -> str:
    """Ask once and report which tool Claude picks. We only look; we don't run the tool."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=300,
        tools=tools,
        tool_choice={"type": "any"},   # must pick a tool, so we can compare the picks
        messages=[{"role": "user", "content": question}],
    )
    block = next(b for b in response.content if b.type == "tool_use")
    return f"{block.name} {block.input}"


def main() -> None:
    questions = [
        "Check my order #12345",
        "I'm priya@example.com, who am I registered as?",
        "Where is 77120?",
    ]
    for q in questions:
        print(f"Q: {q}")
        print(f"   weak   -> {which_tool(weak_tools, q)}")
        print(f"   strong -> {which_tool(strong_tools, q)}")


if __name__ == "__main__":
    main()

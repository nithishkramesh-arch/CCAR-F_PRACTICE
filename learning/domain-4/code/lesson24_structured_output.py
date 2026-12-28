"""
Lesson 24 (full file): Structured output with tool_use and JSON schemas

What it shows
  - The "tool" is really a FORM: Claude fills in extract_invoice's input, and we read it
    from the tool_use block's .input (a Python dict). We never run a function.
  - Forced tool_choice guarantees the extraction happens (on Haiku 5.5; current Sonnet and
    Opus models reject forced tool_choice, see the lesson's model note).
  - "strict": True guarantees the input follows the schema. Without it, required fields and
    types strongly guide Claude but are not enforced.
  - invoice_date is REQUIRED but NULLABLE: Claude must address it, and null is allowed,
    so it has no reason to invent a date. (The sample invoice has no date.)
  - category has "other" (+ category_detail) and "unclear", so Claude isn't forced to
    squeeze a document into a wrong bucket.

Run
  python lesson24_structured_output.py

Expected output (wording will vary)
  {'invoice_number': 'INV-2041',
   'invoice_date': None,                       <- no date in the document, so null
   'vendor': 'Northwind Software Pvt Ltd',
   'category': 'software',
   'line_items': [{'description': 'Annual licence, code-review tool', 'amount': 1200.0},
                  {'description': 'Onboarding workshop (2 days)', 'amount': 800.0}],
   'stated_total': 2000.0, ...}

Cost: under a cent on Haiku 5.5.
"""

from pprint import pprint

import anthropic

from sample_data import INVOICE_TEXT

client = anthropic.Anthropic()

# ---- NEW IN THIS LESSON: the schema is the contract -------------------------------
extract_invoice = {
    "name": "extract_invoice",
    "description": "Record the fields of ONE invoice exactly as they appear in the document.",
    "strict": True,                       # NEW: the input is guaranteed to follow the schema
    "input_schema": {
        "type": "object",
        "properties": {
            "invoice_number": {"type": "string"},
            "invoice_date": {"type": ["string", "null"],
                             "description": "YYYY-MM-DD; null if no date in the document"},
            "vendor": {"type": "string"},
            "category": {"type": "string",
                         "enum": ["software", "hardware", "services", "other", "unclear"]},
            "category_detail": {"type": ["string", "null"],
                                "description": "Required when category is 'other'"},
            "line_items": {"type": "array", "items": {"type": "object", "properties": {
                "description": {"type": "string"}, "amount": {"type": "number"}},
                "required": ["description", "amount"], "additionalProperties": False}},
            "stated_total": {"type": ["number", "null"]},
        },
        "required": ["invoice_number", "vendor", "category", "line_items",
                     "invoice_date", "stated_total"],
        "additionalProperties": False,    # strict schemas list every allowed field
    },
}


def extract(invoice_text: str) -> dict:
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        tools=[extract_invoice],
        tool_choice={"type": "tool", "name": "extract_invoice"},   # must use this tool
        messages=[{"role": "user", "content": "Extract this invoice. Dates as YYYY-MM-DD.\n\n" + invoice_text}],
    )
    return next(b.input for b in response.content if b.type == "tool_use")   # a Python dict
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    data = extract(INVOICE_TEXT)
    pprint(data, sort_dicts=False)
    # Schema guarantees the SHAPE, not the meaning. Lesson 25 checks the meaning.
    print("\nline items add up to:", sum(item["amount"] for item in data["line_items"]))

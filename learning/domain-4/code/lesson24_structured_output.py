"""
Lesson 24 (full file): Structured output with tool_use and JSON schemas

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  Instead of asking someone to "write down the invoice details", you hand them a
  paper form with labelled boxes. They can't forget a box or write a paragraph.
  Here the "tool" is that form: Claude fills it in, and we read the answers.

The file in 3 parts
  1. extract_invoice: a tool whose input_schema is the form. "strict": True plus
     additionalProperties: False makes the API enforce the schema exactly.
       invoice_date is REQUIRED but can be null (the sample has no date), so Claude
       must answer it but has an honest way to say "not there".
       category has "other" (with category_detail) and "unclear", so nothing is
       squeezed into the wrong bucket.
  2. extract(): one call with tool_choice forcing extract_invoice (Haiku 5.5 accepts
     this). We read the tool_use block's .input, a Python dict. No function runs.
  3. The main block prints the extracted fields.

What happens when it runs
  You get a dict that matches the schema, with invoice_date = null rather than a
  made-up date.

Remember for the exam
  - tool_use with a JSON schema is the reliable way to get structured output.
  - Plain tool use guarantees valid JSON; "strict": True also guarantees the
    schema. Neither checks that the VALUES are right (that's Lesson 25).
  - Make a field nullable when the document may not contain it.
  - Sonnet, Opus, Fable and Mythos 5.5/5.6 reject forced tool_choice. On those,
    keep auto, ask for the tool in the message, use strict, and check for tool_use.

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

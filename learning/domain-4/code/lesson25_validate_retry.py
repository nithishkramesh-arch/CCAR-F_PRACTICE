"""
Lesson 25 (full file): Validate, retry with feedback, and know when retrying is pointless

What it shows
  1. A schema guarantees SHAPE. Pydantic checks MEANING: here, that the printed total
     matches the sum of the line items, unless Claude says the document contradicts itself.
  2. On failure, the retry sends back: the document (already in the conversation),
     the failed attempt, and the EXACT validation error. Not just "try again".
  3. A cap on attempts. If it still fails, return None and route to a human.
  The sample invoice really is inconsistent ($380 + $145 + $36 = $561, but it says $571).
  The right final answer is conflict_detected = True, not a "fixed" number.

Run (needs: pip install pydantic)
  python lesson25_validate_retry.py

Expected output (wording will vary; it may succeed on attempt 1)
  attempt 1: {... 'stated_total': 571.0, 'calculated_total': 571.0, 'conflict_detected': False}
     validation failed: calculated_total 571.0 is not the sum of the line items (561.0) ...
  attempt 2: {... 'stated_total': 571.0, 'calculated_total': 561.0, 'conflict_detected': True}
  VALID: INV-3307 conflict_detected=True -> flag for a human to check with the vendor

Cost: about a cent on Haiku 5.5.
"""

import json

import anthropic
from pydantic import BaseModel, ValidationError, model_validator

from sample_data import INCONSISTENT_INVOICE

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"


# ---- NEW IN THIS LESSON: semantic validation with pydantic -------------------------
class LineItem(BaseModel):
    description: str
    amount: float


class Invoice(BaseModel):
    invoice_number: str
    line_items: list[LineItem]
    stated_total: float | None          # the total printed on the document
    calculated_total: float             # Claude's own sum of the line items
    conflict_detected: bool             # True if the document contradicts itself

    @model_validator(mode="after")
    def totals_match(self):
        real_sum = round(sum(item.amount for item in self.line_items), 2)
        # Extra check in this full version: Claude's "own sum" must really be the sum
        if abs(self.calculated_total - real_sum) > 0.01:
            raise ValueError(
                f"calculated_total {self.calculated_total} is not the sum of the line items ({real_sum}); "
                "add the line items again"
            )
        if self.stated_total is not None and abs(self.stated_total - self.calculated_total) > 0.01 \
                and not self.conflict_detected:
            raise ValueError(
                f"stated_total {self.stated_total} != calculated_total {self.calculated_total}; "
                "re-check each line item, or set conflict_detected if the document itself is inconsistent"
            )
        return self
# ---- END NEW ---------------------------------------------------------------------


extraction_tool = {
    "name": "extract_invoice",
    "description": "Record ONE invoice's line items and totals exactly as they appear.",
    "strict": True,                       # shape guaranteed; pydantic below checks the MEANING
    "input_schema": {
        "type": "object",
        "properties": {
            "invoice_number": {"type": "string"},
            "line_items": {"type": "array", "items": {"type": "object", "properties": {
                "description": {"type": "string"}, "amount": {"type": "number"}},
                "required": ["description", "amount"], "additionalProperties": False}},
            "stated_total": {"type": ["number", "null"], "description": "Total printed on the document"},
            "calculated_total": {"type": "number", "description": "Your own sum of the line items"},
            "conflict_detected": {"type": "boolean",
                                  "description": "True if the document's own numbers disagree"},
        },
        "required": ["invoice_number", "line_items", "stated_total", "calculated_total", "conflict_detected"],
        "additionalProperties": False,
    },
}


def call_extraction_tool(messages: list) -> dict:
    """One forced extraction call (Lesson 24). Keeps the conversation valid for retries:
    Claude's tool_use is appended, and the feedback goes in the matching tool_result."""
    r = client.messages.create(model=MODEL, max_tokens=1000, tools=[extraction_tool],
                               tool_choice={"type": "tool", "name": "extract_invoice"},
                               messages=messages)
    block = next(b for b in r.content if b.type == "tool_use")
    messages.append({"role": "assistant", "content": r.content})
    call_extraction_tool.last_id = block.id
    return block.input


# ---- NEW IN THIS LESSON: retry with the exact error, and a cap ---------------------
def extract_with_retry(document: str, max_attempts: int = 3) -> Invoice | None:
    messages = [{"role": "user", "content": f"Extract this invoice:\n\n{document}"}]
    for attempt in range(1, max_attempts + 1):
        data = call_extraction_tool(messages)
        print(f"attempt {attempt}: {data}")
        try:
            return Invoice(**data)
        except ValidationError as err:
            print(f"   validation failed: {err.errors()[0]['msg']}")
            # Send back: the document (already in messages), the failed attempt, the exact errors
            messages.append({"role": "user", "content": [{
                "type": "tool_result",
                "tool_use_id": call_extraction_tool.last_id,
                "is_error": True,
                "content": (f"Your previous extraction:\n{json.dumps(data)}\n\n"
                            f"It failed validation:\n{err}\n\nCorrect it using the document above."),
            }]})
    return None   # still failing: route to a human, don't loop forever
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    invoice = extract_with_retry(INCONSISTENT_INVOICE)
    if invoice is None:
        print("GAVE UP after 3 attempts -> send to the human review queue")
    elif invoice.conflict_detected:
        print(f"VALID: {invoice.invoice_number} conflict_detected=True -> flag for a human to check with the vendor")
    else:
        print(f"VALID: {invoice.invoice_number} total {invoice.calculated_total}")

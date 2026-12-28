"""
Lesson 25 (full file): Validate, retry with feedback, and know when retrying is pointless

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  A form can be filled in neatly and still be wrong: the total box says $571 when
  the items add up to $561. A good checker sends it back saying exactly which box
  is wrong and why. And if the original receipt itself is wrong, no amount of
  sending it back will fix it: you flag it for a person.

The file in 3 parts
  1. LineItem and Invoice: Pydantic models. Invoice checks that the stated total
     equals the sum of the line items, UNLESS conflict_detected is true (Claude is
     saying "the document contradicts itself").
  2. call_extraction_tool(): one forced extraction call (Lesson 24). It returns the
     extracted input and the tool_use id, so a retry can answer that exact call.
  3. extract_with_retry(): validate; on failure, send back the failed attempt and
     the EXACT error as a tool_result (the document is already in the conversation)
     and try again. After the attempt cap, return None so a human handles it.

What happens when it runs
  The sample invoice really is inconsistent ($380 + $145 + $36 = $561, printed
  $571). Attempt 1 usually fails validation. After the error feedback, the right
  final answer is conflict_detected = True, not a "corrected" number.

Remember for the exam
  - Retry with the document + the failed extraction + the specific error.
  - Retrying helps with format and structure mistakes. It can't recover
    information that isn't in the document: route those to a human.
  - Schemas catch syntax; your validators catch meaning.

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
        # Claude's "own sum" must really be the sum, or a copied total slips through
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


def call_extraction_tool(messages: list) -> tuple[dict, str]:
    """One forced extraction call (Lesson 24). Keeps the conversation valid for retries:
    Claude's tool_use is appended, and the feedback goes in the matching tool_result."""
    r = client.messages.create(model=MODEL, max_tokens=1000, tools=[extraction_tool],
                               tool_choice={"type": "tool", "name": "extract_invoice"},
                               messages=messages)
    block = next(b for b in r.content if b.type == "tool_use")
    messages.append({"role": "assistant", "content": r.content})
    return block.input, block.id


# ---- NEW IN THIS LESSON: retry with the exact error, and a cap ---------------------
def extract_with_retry(document: str, max_attempts: int = 3) -> Invoice | None:
    messages = [{"role": "user", "content": f"Extract this invoice:\n\n{document}"}]
    for attempt in range(1, max_attempts + 1):
        data, tool_use_id = call_extraction_tool(messages)
        print(f"attempt {attempt}: {data}")
        try:
            return Invoice(**data)
        except ValidationError as err:
            print(f"   validation failed: {err.errors()[0]['msg']}")
            # Send back: the document (already in messages), the failed attempt, the exact errors
            messages.append({"role": "user", "content": [{
                "type": "tool_result",
                "tool_use_id": tool_use_id,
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

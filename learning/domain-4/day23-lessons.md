# Day 23 (Thu Jan 21): Lessons

Questions for today: [Day 23 questions](day23-questions.md)

**Contents**

- [Lesson 25: Validate, retry with feedback, and know when retrying is pointless](#lesson-25-validate-retry-with-feedback-and-know-when-retrying-is-pointless)

## Lesson 25: Validate, retry with feedback, and know when retrying is pointless

*Exam task 4.4 · Domain 4*

### 1. The idea

After extraction, check the result with code; if it fails, send Claude the document, its previous answer **and the exact error**, so it can correct itself. But if the information simply isn't in the document, no number of retries will help.

### 2. The analogy

A teacher marking homework. Writing "wrong, try again" teaches nothing. Writing "**line 3: your column doesn't add up to the total**" lets the student fix it. But if the question asked for a fact that isn't in the textbook at all, retrying forever won't make it appear: the student needs a different book.

### 3. The picture

```mermaid
flowchart LR
    X["Extract with<br/>tool_use"] --> V{"Validate<br/>in code"}
    V -- passes --> OK["Store result"]
    V -- fails: fixable --> R["Retry with: document +<br/>failed extraction +<br/>exact error"]
    R --> V
    V -- fails: info not in document --> H["Stop retrying:<br/>mark missing or route to a human"]
```

**Will a retry help?**

| Failure | Retry helps? |
| --- | --- |
| Date in the wrong format | Yes |
| A value put in the wrong field | Yes |
| Line items don't add up to the total because of a misread number | Yes |
| The information is only in another document you didn't provide | **No** |
| The field genuinely doesn't exist in this document | **No**: `null` is the right answer |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Validation** | Code that checks extracted data against rules |
| **Pydantic** | A Python library that validates data against a model class |
| **Retry with error feedback** | Re-asking Claude with the specific validation errors included |
| **Semantic validation** | Checking meaning (totals add up), not just structure |
| **calculated_total vs stated_total** | Claude adds the line items itself **and** copies the total printed on the document, so code can compare them |
| **conflict_detected** | A true/false field Claude sets when the source contradicts itself |
| **detected_pattern** | A field naming which code pattern triggered a finding, so you can study which findings developers dismiss |

### 5. Tiny code

Save as `exercise-3-extraction/lesson25.py`. Install with `pip install pydantic`.

```python
import json
from pydantic import BaseModel, ValidationError, model_validator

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
        if self.stated_total is not None and abs(self.stated_total - self.calculated_total) > 0.01 \
                and not self.conflict_detected:
            raise ValueError(
                f"stated_total {self.stated_total} != calculated_total {self.calculated_total}; "
                "re-check each line item, or set conflict_detected if the document itself is inconsistent"
            )
        return self

def extract_with_retry(document: str, max_attempts: int = 3) -> Invoice | None:
    messages = [{"role": "user", "content": f"Extract this invoice:\n\n{document}"}]
    for _ in range(max_attempts):
        data = call_extraction_tool(messages)          # tool_use call from Lesson 24
        try:
            return Invoice(**data)
        except ValidationError as err:
            # Send back: the document (already in messages), the failed attempt, the exact errors
            messages.append({"role": "user", "content":
                f"Your previous extraction:\n{json.dumps(data)}\n\n"
                f"It failed validation:\n{err}\n\nCorrect it using the document above."})
    return None   # still failing: route to a human, don't loop forever
```

(For brevity, the extraction call's own tool_use/tool_result turns are hidden inside `call_extraction_tool`.)

**detected_pattern for review findings:** add a field such as `"detected_pattern": "unchecked_none_return"` to each finding. When developers dismiss findings, you can count which patterns get dismissed most, and fix the prompt for exactly those.

**Full runnable file:** [lesson25_validate_retry.py](code/lesson25_validate_retry.py) includes call_extraction_tool and an invoice whose total really is wrong, so you can watch the retry end with conflict_detected.

### 6. Exam tips

- Retry with error feedback: include the original document, the failed extraction and the **specific** validation errors.
- Retries fix format and structure problems; they **can't** create information that isn't in the source.
- Schemas remove syntax errors; semantic errors (totals, wrong fields) need validation.
- Self-correction: extract `calculated_total` next to `stated_total`, and a `conflict_detected` flag for inconsistent sources.
- `detected_pattern` fields enable systematic analysis of false positives.

### Next

Now answer the [Lesson 25 questions](day23-questions.md#lesson-25-questions).

# Day 22 (Wed Jan 20): Lessons

Questions for today: [Day 22 questions](day22-questions.md)

**Contents**

- [Lesson 24: Structured output with tool_use and JSON schemas](#lesson-24-structured-output-with-tool_use-and-json-schemas)

## Lesson 24: Structured output with tool_use and JSON schemas

*Exam task 4.3 · Domain 4*

### 1. The idea

The most reliable way to get structured data out of Claude is to define an "extraction tool" whose input schema **is** the structure you want: Claude fills it in as a tool call, so you always get parsed JSON, never broken syntax. Add `"strict": true` to the tool and the input is also **guaranteed to follow the schema** (every required field present, the right types). But valid isn't the same as correct, so design the schema to stop Claude inventing values.

### 2. The analogy

A paper form versus a blank sheet. Ask someone to "write down your details" on a blank sheet and you get every layout imaginable. Hand them a **form with boxes** and every answer lands in the right place. A good form also has a **"not applicable"** box, so people don't scribble a made-up answer just to fill a required field, and an **"Other: ______"** option for cases the form designer didn't foresee.

### 3. The picture

| Design choice | Why |
| --- | --- |
| Use a tool's `input_schema` for the output | Always parsed JSON: no syntax errors |
| Add `"strict": true` to the tool definition | Guarantees the input follows the schema: required fields present, right types |
| Make a field **nullable** if documents may not contain it | Stops Claude inventing a value to fill a required field |
| `enum` with `"other"` + a detail field | Handles categories you didn't foresee |
| `enum` value `"unclear"` | An honest answer for ambiguous sources |
| Format rules in the prompt (e.g. "dates as YYYY-MM-DD") | Normalises messy source formatting |
| Remember: schemas stop **syntax** errors, not **semantic** ones | Line items can still fail to add up to the total; Lesson 25 checks that |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Extraction tool** | A tool defined only so Claude can return data in its schema; you don't "run" anything |
| **Schema-compliant** | Matches the schema's structure and types. Guaranteed only with strict mode |
| **Strict mode** | `"strict": true` on a tool definition: the API makes the tool input follow the schema exactly |
| **Syntax error** | Broken JSON, like a missing bracket. tool_use removes these |
| **Semantic error** | Valid JSON with wrong meaning, like totals that don't add up |
| **Required vs optional** | Must be present vs may be left out |
| **Nullable** | Allowed to be `null` when the value isn't in the source |
| **Enum** | A fixed list of allowed values |

### 5. Tiny code

Save as `exercise-3-extraction/lesson24.py`.

```python
import anthropic

client = anthropic.Anthropic()

extract_invoice = {
    "name": "extract_invoice",
    "description": "Record the fields of ONE invoice exactly as they appear in the document.",
    "strict": True,                       # input is guaranteed to follow the schema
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

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    tools=[extract_invoice],
    tool_choice={"type": "tool", "name": "extract_invoice"},   # must use this tool
    messages=[{"role": "user", "content": "Extract this invoice. Dates as YYYY-MM-DD.\n\n" + invoice_text}],
)
data = next(b.input for b in response.content if b.type == "tool_use")   # a Python dict
print(data)
```

**Points to notice:**

- `invoice_date` is **required but nullable**: Claude must address it, but `null` is a valid answer, so it has no reason to invent a date.
- `category` has `"other"` (with `category_detail`) and `"unclear"`.
- **Forced `tool_choice`** guarantees this extraction runs. With **several** schemas and unknown document types, use `{"type": "any"}` instead, so Claude picks the right one (Lesson 13).
- **`"strict": True`** makes the API enforce the schema. Without it, `required` and the types strongly guide Claude, but it can occasionally leave out a field or send `"2"` instead of `2`.
- The data comes out of the **tool_use block's `input`**, not the text.
- **Model note:** forced and `any` `tool_choice` work on Haiku 5.5 (used here). The current Sonnet and Opus models reject them with a 400 error; on those, leave `tool_choice` as `auto`, ask for the tool in the message, and rely on `"strict": true` for the schema. The exam concept is unchanged.

**Full runnable file:** [lesson24_structured_output.py](code/lesson24_structured_output.py) the complete extraction on a sample invoice with no date, so you can see null instead of an invented date.

### 6. Exam tips

- tool_use with a JSON schema is the most reliable way to get structured output; it removes JSON syntax errors. **Strict mode** (`"strict": true`) also guarantees the input follows the schema.
- It does **not** prevent semantic errors (wrong fields, totals that don't add up).
- `auto` may return text; `any` guarantees a tool call when several schemas exist; forced guarantees one specific tool, e.g. `extract_metadata` before enrichment.
- Make fields nullable when the source may not contain them, so Claude doesn't fabricate values.
- Use `"other"` + detail for extensible categories, and `"unclear"` for ambiguous cases.
- Put format normalisation rules in the prompt alongside the strict schema.

### Next

Now answer the [Lesson 24 questions](day22-questions.md#lesson-24-questions).

# Day 21 (Tue Jan 19): Lessons

Questions for today: [Day 21 questions](day21-questions.md)

**Contents**

- [Lesson 23: Few-shot examples](#lesson-23-few-shot-examples)

## Lesson 23: Few-shot examples

*Exam task 4.2 · Domain 4*

### 1. The idea

When detailed instructions still give inconsistent results, add 2–4 carefully chosen **examples** to the prompt: they show the exact format and, most importantly, **how to handle the tricky cases**, including why one choice beats the alternatives.

### 2. The analogy

Training a new cashier. A rule book says "check ID for age-restricted items". That's clear for beer. But what about cooking wine? A cold remedy? Showing them **three real examples**, including the tricky ones and **why** each was decided that way, teaches them to judge new cases they've never seen. That's the power of examples: not memorising, but **learning the judgment**.

### 3. The picture

What good few-shot examples do:

| Goal | What the example shows |
| --- | --- |
| Consistent output format | The exact layout: location, issue, severity, suggested fix |
| Handling ambiguous cases | A borderline input, the choice made, and why the other options were rejected |
| Fewer false positives | A pattern that **looks** wrong but is acceptable, next to one that's a genuine issue |
| Better extraction | Documents with different structures (inline citations vs a bibliography) handled correctly |
| No made-up values | A document missing a field, with `null` as the right answer |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Few-shot prompting** | Including a few worked examples in the prompt |
| **Zero-shot** | Instructions only, no examples |
| **Ambiguous case** | An input where the right action isn't obvious |
| **Generalise** | Apply the judgment shown in examples to new, unseen cases |
| **Hallucination** | Claude inventing a value that isn't in the source |

### 5. Tiny code

Few-shot examples for an ambiguous tool choice, showing the reasoning:

```python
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
```

Notice that each example says **why**, and why **not** the alternative. That's what lets Claude handle message number 4, which looks like none of these.

**Few-shot for extraction with varied documents:**

```text
Example A: a paper with inline citations "(Rao, 2024)" -> authors: ["Rao"], year: 2024
Example B: a paper with a numbered bibliography "[3] Rao, S. (2024)" -> same output
Example C: a report with no author anywhere -> authors: null   (don't invent one)
```

**Full runnable file:** [lesson23_few_shot.py](code/lesson23_few_shot.py) routes four messages (the fourth like none of the examples) and runs the extraction examples on three documents.

### 6. Exam tips

- Few-shot examples are the most effective fix when detailed instructions still give inconsistent format or quality.
- Use 2–4 **targeted** examples for the ambiguous cases, showing the reasoning and why alternatives were rejected.
- Examples let Claude generalise judgment to new patterns, not just match the listed cases.
- Show acceptable patterns next to genuine issues to reduce false positives.
- In extraction, examples of varied document structures reduce hallucination and fix empty or null required fields. The guide's examples: inline citations vs bibliographies, methodology sections vs details embedded in the text, and informal measurements (like "a cup" or "a handful").
- Other ambiguous cases the guide names for few-shot: tool selection for ambiguous requests, and branch-level test coverage gaps (a function is tested, but one of its `if` branches never is).
- But the first fix for **tool selection** is still better descriptions (Lesson 11). Few-shot comes after.

### Next

Now answer the [Lesson 23 questions](day21-questions.md#lesson-23-questions).

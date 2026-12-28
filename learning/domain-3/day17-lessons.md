# Day 17 (Wed Jan 13): Lessons

Questions for today: [Day 17 questions](day17-questions.md)

**Contents**

- [Lesson 20: Getting better results step by step](#lesson-20-getting-better-results-step-by-step)

## Lesson 20: Getting better results step by step

*Exam task 3.5 · Domain 3*

### 1. The idea

When Claude Code's first attempt isn't right, the fastest way to improve it is to show, not describe: give concrete input/output examples, share failing tests, let Claude ask you questions first, and decide whether to report problems together or one at a time.

### 2. The analogy

Teaching a new tailor. "Make it fit nicely" gets you anything. **Showing them a shirt that fits** gets you what you want. **Trying it on and pointing at the tight shoulder** (a failing test) fixes the next version. A good tailor also **asks questions before cutting**: "slim or relaxed? for work or a wedding?" (the interview pattern).

### 3. The picture

Four techniques and when to use each:

| Technique | Use when | Example |
| --- | --- | --- |
| **2–3 input/output examples** | Prose descriptions keep being interpreted differently | Show 3 date strings and the exact output you want |
| **Test-driven iteration** | You can define "correct" as tests | Write the tests first, run, share the failures, repeat |
| **Interview pattern** | The domain is unfamiliar, with hidden considerations | "Before implementing the cache, ask me what you need to know" |
| **All issues in one message** | Problems **interact**: fixing one affects another | Validation and error-message format depend on each other |
| **One issue at a time** | Problems are **independent** | A typo in one file, a missing test in another |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Iterative refinement** | Improving output over several rounds of feedback |
| **Input/output example** | One sample input and the exact output you expect |
| **Test-driven iteration** | Write tests first, then improve the code until they pass |
| **Interview pattern** | Asking Claude to question you before it builds, to surface things you hadn't thought of |
| **Interacting issues** | Problems whose fixes affect each other |

### 5. Tiny code

**Examples beat descriptions.** Instead of "normalise the phone numbers properly", give:

```text
Convert phone numbers to this exact format. Examples:
"98765 43210"        -> "+91 98765 43210"
"+91-98765-43210"    -> "+91 98765 43210"
"098765 43210"       -> "+91 98765 43210"
Empty or null        -> null (don't guess)
```

**Test-driven iteration, in four steps:**

1. **Write the tests first**, covering normal behaviour, edge cases and performance.
2. **Ask Claude for the code** and run the tests.
3. **Share the failing tests** with Claude, exactly as they failed.
4. **Repeat** until every test passes.

```python
# tests/test_phone.py: write this FIRST
from phone import normalise

def test_spaces():        assert normalise("98765 43210") == "+91 98765 43210"
def test_dashes():        assert normalise("+91-98765-43210") == "+91 98765 43210"
def test_leading_zero():  assert normalise("098765 43210") == "+91 98765 43210"
def test_none():          assert normalise(None) is None   # edge case
```

Then in Claude Code: "Implement `normalise` in phone.py so all tests in tests/test_phone.py pass." Run `pytest`, paste the failures back, repeat.

**Fixing an edge case:** when a migration script breaks on null values, give a specific test case, input `None` and expected output `null` in the database, rather than "handle nulls better".

**Interview pattern:**

```text
I need a cache for our product API. Before you write any code, ask me
the questions you need answered: invalidation, failure modes, sizes.
```

**Full example folder:** [lesson20_tdd/](code/lesson20_tdd/) the tests, a deliberately weak first phone.py, a finished solution and the prompts, ready for the four-step loop.

### 6. Exam tips

- Concrete input/output examples (2–3) are the most effective fix when descriptions are interpreted inconsistently.
- Test-driven iteration: write tests covering behaviour, edge cases and performance first, then share failures to guide improvement.
- Interview pattern: let Claude surface considerations (cache invalidation, failure modes) before implementing in unfamiliar territory.
- Interacting problems → one detailed message covering all of them. Independent problems → fix one at a time.

### Next

Now answer the [Lesson 20 questions](day17-questions.md#lesson-20-questions).

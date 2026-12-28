# Lesson 20: test-driven iteration, ready to try

## How this works (plain language)

**The analogy.** Instead of describing the perfect cake in words, you give the baker the taste test first: "it must pass these five checks". They bake, you run the checks, you tell them exactly which ones failed, and they adjust.

**What each piece does:**
- **`tests/test_phone.py`:** five tests covering normal and edge cases. They define "done".
- **`phone.py`:** a weak first attempt on purpose, so most tests fail at the start.
- **`prompts.md`:** the prompt to give Claude, including the exact failing output.
- **`phone_solution.py`:** one correct version to compare with afterwards.

**Remember for the exam:** writing tests first and feeding back the exact failures is the most reliable way to get correct code from Claude, especially for edge cases. Concrete input/output examples beat descriptions in words.

```bash
pip install pytest
cd learning/domain-3/code/lesson20_tdd
pytest                 # step 2: expect 4 of 5 tests to fail
claude                 # step 3: paste the failures, use the prompt in prompts.md
pytest                 # step 4: repeat until all pass
```

`phone.py` starts as a weak first attempt on purpose. `phone_solution.py` is one correct version to compare with afterwards. To see it pass, change the test's import line to `from phone_solution import normalise` and run `pytest`: all 5 tests pass.

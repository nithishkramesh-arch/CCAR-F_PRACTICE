# Lesson 20: test-driven iteration, ready to try

```bash
pip install pytest
cd learning/domain-3/code/lesson20_tdd
pytest                 # step 2: expect 4 of 5 tests to fail
claude                 # step 3: paste the failures, use the prompt in prompts.md
pytest                 # step 4: repeat until all pass
```

`phone.py` starts as a weak first attempt on purpose. `phone_solution.py` is one correct version to compare with afterwards. To see it pass, change the test's import line to `from phone_solution import normalise` and run `pytest`: all 5 tests pass.

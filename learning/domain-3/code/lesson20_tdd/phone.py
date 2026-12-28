"""
Lesson 20: the function under test. It starts as a deliberately incomplete first
attempt, the kind of code you'd get from "normalise the phone numbers properly".

Step 2: run `pytest` and watch tests fail.
Step 3: in Claude Code, paste the failures exactly and say:
        "Implement normalise in phone.py so all tests in tests/test_phone.py pass."
Step 4: run pytest again; repeat until everything passes.

A finished version is in phone_solution.py, so you can compare after you've tried.
"""


def normalise(raw):
    # First attempt: only handles the spaces case. Several tests fail.
    return "+91 " + raw

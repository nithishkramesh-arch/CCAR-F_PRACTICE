# Lesson 20 prompts to paste into Claude Code

## Examples beat descriptions
Instead of "normalise the phone numbers properly", give:

```text
Convert phone numbers to this exact format. Examples:
"98765 43210"        -> "+91 98765 43210"
"+91-98765-43210"    -> "+91 98765 43210"
"098765 43210"       -> "+91 98765 43210"
Empty or null        -> null (don't guess)
```

## Test-driven iteration
```text
Implement normalise in phone.py so all tests in tests/test_phone.py pass.
Here are the current failures:
<paste the pytest output exactly>
```

## Interview pattern
```text
I need a cache for our product API. Before you write any code, ask me
the questions you need answered: invalidation, failure modes, sizes.
```

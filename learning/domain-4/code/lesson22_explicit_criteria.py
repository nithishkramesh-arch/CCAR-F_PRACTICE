"""
Lesson 22 (full file): Explicit criteria, fewer false alarms

What it shows
  The same code is reviewed twice:
    VAGUE_PROMPT  -> "Review this code and point out any problems." (style noise, mixed severities)
    REVIEW_PROMPT -> explicit categories to report, what NOT to report, and severity
                     levels defined by code examples
  The explicit prompt should report the 4 real problems and skip the style points.

Run
  python lesson22_explicit_criteria.py

Expected output (wording and counts will vary)
  ===== VAGUE prompt =====
  ... 8-12 points, including docstrings, naming, the loop variable 'x' ...
  ===== EXPLICIT prompt =====
  line 6  | Bugs     | high   | items can be None ...
  line 9  | Bugs     | medium | naive datetimes ignore time zones ...
  line 12 | Security | high   | SQL injection ...
  line 15 | Misleading docs | low | docstring says it sends an email; it only prints ...

Cost: about a cent on Haiku 5.5.
"""

import anthropic

from sample_data import REVIEW_CODE

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

VAGUE_PROMPT = "Review this code and point out any problems."

# ---- NEW IN THIS LESSON: explicit criteria + severity defined by examples ------------
REVIEW_PROMPT = """Review the code below.

REPORT only these categories:
- Bugs: wrong results, crashes, unhandled None or empty input
- Security: secrets in code, injection, unvalidated user input
- Data loss: writes that can overwrite or delete data unexpectedly
- Misleading docs: a comment or docstring that claims behaviour the code doesn't have

DO NOT REPORT:
- Style, formatting, naming style (camelCase vs snake_case, short names)
- Our accepted patterns: bare `print` for debug logging, single-letter loop variables
- Comments, unless a comment claims behaviour the code does not have

SEVERITY:
- high: can crash or corrupt data. Example: `total = sum(x.price for x in items)` where items can be None
- medium: wrong result in an edge case. Example: `days = (end - start).days` ignoring time zones
- low: misleading but harmless. Example: a comment or docstring that describes behaviour the code no longer has

For each finding give: file, line, category, severity, issue, suggested fix.
"""
# ---- END NEW ---------------------------------------------------------------------


def ask(prompt: str) -> str:
    r = client.messages.create(model=MODEL, max_tokens=1200,
                               messages=[{"role": "user", "content": prompt}])
    return "".join(b.text for b in r.content if b.type == "text")


def numbered(code: str) -> str:
    """Line numbers make 'line N' findings checkable."""
    return "\n".join(f"{i:>3}  {line}" for i, line in enumerate(code.splitlines(), 1))


if __name__ == "__main__":
    code = f"File: customers.py\n```\n{numbered(REVIEW_CODE)}\n```"
    print("===== VAGUE prompt =====")
    print(ask(f"{VAGUE_PROMPT}\n\n{code}"))
    print("\n===== EXPLICIT prompt =====")
    print(ask(f"{REVIEW_PROMPT}\n{code}"))

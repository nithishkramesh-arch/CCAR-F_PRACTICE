"""
Lesson 27 (full file): Independent reviewers and multi-pass review

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  Proofreading your own essay right after writing it, you read what you MEANT to
  write. A friend who only sees the page reads what's actually there. A fresh
  Claude conversation is that friend.

The file in 4 parts
  1. ask(): one API call. Pass `history` to continue a conversation; leave it out
     to start a brand-new one.
  2. generate(): instance 1 writes the code.
  3. independent_review(): a NEW conversation that sees only the code, not the
     reasoning that produced it.
  4. self_review(): for comparison, the SAME conversation is asked to check its
     own work.

What happens when it runs
  You see the code, the independent review and the self-review. The independent
  review usually finds more, because it doesn't share the generator's assumptions.

Remember for the exam
  - A model reviewing its own output in the same session tends to agree with itself.
    Use a separate instance without the generation context.
  - For big changes, review each file on its own, then do a separate pass for
    problems that cross files.

Run
  python lesson27_independent_review.py

Expected output (wording will vary)
  ===== generated code =====
  import csv ...
  ===== self-review (same conversation) =====
  The code looks correct and handles the main cases...      <- often mild
  ===== independent review (fresh conversation) =====
  - line 9 | amount parsed with float() and no try/except | high | confidence: high
  - line 4 | file opened without encoding ... | low | confidence: medium

Cost: about 1–2 cents on Haiku 5.5.
"""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"


def ask(prompt: str, history: list | None = None) -> tuple[str, list]:
    """One call. Pass `history` to continue a conversation; omit it for a fresh one."""
    messages = (history or []) + [{"role": "user", "content": prompt}]
    r = client.messages.create(model=MODEL, max_tokens=1500, messages=messages)
    text = "".join(b.text for b in r.content if b.type == "text")
    return text, messages + [{"role": "assistant", "content": text}]


# ---- NEW IN THIS LESSON: generator and reviewer are separate instances ----------------
def generate(task: str) -> tuple[str, list]:
    return ask(f"Write Python code for: {task}. Reply with the code only.")    # instance 1


def independent_review(code: str) -> str:
    # A brand-new conversation: it sees ONLY the code, not the generator's reasoning
    text, _ = ask(
        "Review this code for bugs and security issues. For each finding give "
        "file, line, issue, severity, and your confidence (high/medium/low).\n\n" + code
    )
    return text
# ---- END NEW ---------------------------------------------------------------------


def self_review(history: list) -> str:
    text, _ = ask("Now review the code you just wrote for bugs and security issues.", history)
    return text


if __name__ == "__main__":
    code, generator_history = generate("parse refund requests from a CSV file with columns order_id, amount, reason")
    print("===== generated code =====\n" + code)
    print("\n===== self-review (same conversation) =====\n" + self_review(generator_history))
    print("\n===== independent review (fresh conversation) =====\n" + independent_review(code))

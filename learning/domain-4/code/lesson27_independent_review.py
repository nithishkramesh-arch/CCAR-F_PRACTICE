"""
Lesson 27 (full file): Independent reviewers and multi-pass review

What it shows
  Instance 1 GENERATES code. Instance 2 REVIEWS it in a brand-new conversation that
  sees ONLY the code, not the generator's reasoning, so it doesn't inherit the
  generator's assumptions. Asking the generator "check your own work" in the same
  conversation is weaker: it tends to agree with itself.

  For comparison the file also runs a SELF-review (same conversation). Compare the two.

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

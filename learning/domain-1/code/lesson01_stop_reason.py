"""
Lesson 1 (full file): What an agent loop is — reading stop_reason

What it shows
  Claude tells you WHY it stopped in `response.stop_reason`. The same question is
  asked twice: with too little room (max_tokens=20) and with enough room (300).

Run
  python lesson01_stop_reason.py

Expected output (wording will vary)
  stop_reason: max_tokens      <- cut off: the answer is incomplete
  answer: I'm Claude, an AI assistant made by...
  ----------------------------------------
  stop_reason: end_turn        <- Claude finished on its own
  answer: I'm Claude, an AI assistant made by Anthropic. ...

Cost: a fraction of a cent on Haiku 5.5. Needs ANTHROPIC_API_KEY in your environment.
"""

import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
MODEL = "claude-haiku-5-5"      # small, cheap model for practice


# ---- NEW IN THIS LESSON ----------------------------------------------------------
def ask(question: str, max_tokens: int) -> None:
    """Send one message and show WHY Claude stopped, then WHAT it wrote."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,  # the most Claude may write in this reply
        messages=[{"role": "user", "content": question}],
    )
    print("stop_reason:", response.stop_reason)  # WHY Claude stopped

    # The reply is a LIST of content blocks. Join the text ones (safer than [0]).
    text = "".join(block.text for block in response.content if block.type == "text")
    print("answer:", text)

    # Production habit: never treat a cut-off answer as complete.
    if response.stop_reason == "max_tokens":
        print("(warning: answer was cut off — raise max_tokens or ask for less)")
    print("-" * 40)
# ---- END NEW ---------------------------------------------------------------------


def main() -> None:
    ask("Who are you? Answer in 3 sentences.", max_tokens=20)   # too little room
    ask("Who are you? Answer in 3 sentences.", max_tokens=300)  # enough room


if __name__ == "__main__":
    main()

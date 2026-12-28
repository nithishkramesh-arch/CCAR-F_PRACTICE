"""
Lesson 1 (full file): What an agent loop is — reading stop_reason

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  You ask a friend a question, but you tell them "answer in 20 words, max".
  If they run out of words mid-sentence, they stop. When they hand the answer back,
  they also tell you WHY they stopped: "I finished" or "I ran out of words".
  stop_reason is that "why".

The file in 3 parts
  1. Setup: client = anthropic.Anthropic() connects to Claude using your API key.
     MODEL picks the small, cheap model.
  2. ask(question, max_tokens): sends ONE message, then prints
       - response.stop_reason  -> WHY Claude stopped
       - the text              -> WHAT Claude wrote
     response.content is a LIST of blocks (text now; tool requests later), so we
     join the text blocks instead of assuming there's exactly one.
  3. main(): asks the same question twice, once with 20 tokens (too little room)
     and once with 300 (enough room).

What happens when it runs
  1st call: Claude runs out of room -> stop_reason "max_tokens" -> half an answer,
            and the warning line prints.
  2nd call: Claude finishes        -> stop_reason "end_turn"   -> full answer.

Remember for the exam
  Always check stop_reason before trusting an answer. "max_tokens" means the answer
  is cut off; "end_turn" means Claude finished; "tool_use" (Lesson 2) means Claude
  wants you to run a tool.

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

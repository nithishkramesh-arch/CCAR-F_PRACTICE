"""
Lesson 9 (full file): Fixed steps vs adaptive steps — prompt chaining for a code review

HOW THIS WORKS (plain language)
-------------------------------
The analogy: checking a building
  One inspector checking the whole building in one walk gives the first rooms a
  careful look and rushes the rest. Better: one careful check PER ROOM, then a
  separate check of how the rooms connect (wiring, pipes between them).

The file in 3 parts
  1. SAMPLE_FILES: three small files with bugs planted on purpose:
       payments.py -> SQL built with an f-string (injection)
       orders.py   -> calls charge(total, customer_id), but charge expects
                      (customer_id, amount): the arguments are swapped
       api.py      -> catches every error and still returns 200 OK
  2. ask(prompt): one call to Claude, returns the text. Nothing new.
  3. review_pull_request(files), a FIXED chain of two steps:
       Step 1: a loop, one ask() PER FILE: "review ONLY this file"
               -> each file gets Claude's full attention
       Step 2: ONE integration ask(): the step-1 notes plus the code, with
               "look ONLY for problems BETWEEN files"
               -> this is the only step that can see the swapped arguments,
                  because that bug needs two files side by side
     It returns the per-file notes plus a "Cross-file issues" section.

What happens when it runs
  3 file reviews print "done", then the full review: per-file findings
  (injection, swallowed errors) and a cross-file finding (the swapped arguments).

Remember for the exam
  Fixed steps you know in advance -> prompt chaining (this file).
  Steps that depend on what you find -> an adaptive agent loop.
  For big reviews: per-file passes for local bugs, then an integration pass.

Run
  python lesson09_prompt_chaining.py

Expected output (wording will vary)
  reviewing payments.py ... done
  reviewing orders.py ... done
  reviewing api.py ... done
  ## payments.py
  - SQL injection: the query is built with an f-string ...
  ...
  ## Cross-file issues
  - orders.py passes (amount, customer) but charge() expects (customer, amount) ...

Cost: about 1–2 cents on Haiku 5.5 (4 calls).
"""

import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

# Sample pull request: file name -> file contents
SAMPLE_FILES = {
    "payments.py": '''
def charge(customer_id, amount):
    query = f"UPDATE balances SET total = total - {amount} WHERE id = '{customer_id}'"
    db.execute(query)
    return {"ok": True}
''',
    "orders.py": '''
from payments import charge

def place_order(customer_id, basket):
    total = sum(item["price"] for item in basket)
    return charge(total, customer_id)
''',
    "api.py": '''
from orders import place_order

def handle_post(request):
    try:
        return 200, place_order(request["customer_id"], request["basket"])
    except Exception:
        return 200, {"ok": True}
''',
}


def ask(prompt: str) -> str:
    r = client.messages.create(
        model=MODEL, max_tokens=800, messages=[{"role": "user", "content": prompt}]
    )
    return "".join(b.text for b in r.content if b.type == "text")


# ---- NEW IN THIS LESSON: the two-step chain ---------------------------------------
def review_pull_request(files: dict[str, str]) -> str:
    # Step 1: one focused pass per file, so every file gets full attention
    local_findings = {}
    for name, code in files.items():
        print(f"reviewing {name} ... ", end="", flush=True)
        local_findings[name] = ask(
            f"Review ONLY this file for bugs and security issues. Be brief: bullet points.\n"
            f"File: {name}\n```\n{code}\n```"
        )
        print("done")

    # Step 2: one integration pass, focused on how the files connect.
    # It gets the code too, because a signature mismatch needs both files side by side.
    summary = "\n\n".join(f"## {n}\n{f}" for n, f in local_findings.items())
    all_code = "\n\n".join(f"File: {n}\n```\n{c}\n```" for n, c in files.items())
    integration = ask(
        "These are per-file review notes and the files. Look ONLY for problems BETWEEN files: "
        "data passed in the wrong shape, mismatched function signatures, "
        f"inconsistent error handling.\n\n{summary}\n\n{all_code}"
    )
    return summary + "\n\n## Cross-file issues\n" + integration
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    print()
    print(review_pull_request(SAMPLE_FILES))

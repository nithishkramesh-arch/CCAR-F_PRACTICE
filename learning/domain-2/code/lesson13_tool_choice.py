"""
Lesson 13 (full file): Which agent gets which tools, and tool_choice

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  tool_choice is how much freedom you give a new employee:
    auto   -> "use the tools if you think you need them"
    any    -> "you must use a tool, you pick which"
    forced -> "use THIS tool, now"
  And for a risky job you don't hand them a master key; you give them a key that
  only opens the rooms they need.

The file in 3 parts
  1. compare_settings(): sends the same document three times, once per setting,
     and prints stop_reason and which tool (if any) Claude called.
  2. forced_then_auto(): call 1 forces extract_metadata, because everything else
     depends on it. From call 2 the setting switches to auto, so Claude picks the
     next tool (lookup_vendor) based on what the metadata showed.
  3. load_document(): a CONSTRAINED tool. Instead of "fetch any URL", it only loads
     PDF, DOCX or TXT files from docs.example.com. Anything else gets a validation
     error that isn't retryable: the same URL will always fail.

What happens when it runs
  auto may answer in text; any and forced always produce a tool call; the forced
  run always calls extract_metadata. Then the forced-then-auto run, then the two
  load_document checks.

Remember for the exam
  - Need a guaranteed tool call? any (Claude picks) or forced (you pick).
  - "This step must run first" -> force it on the first call, then switch to auto.
  - Give each agent only the tools its role needs, and prefer narrow tools over
    general ones.
  - Model note: this file uses Haiku 5.5. Sonnet, Opus, Fable and Mythos 5.5/5.6
    reject forced and "any" with a 400 error. There, keep auto, ask for the tool
    in the message, and check a tool_use block came back.

Run
  python lesson13_tool_choice.py

Expected output (wording will vary)
  auto   -> stop_reason=end_turn  (text: "This is an invoice from ...")   or a tool call
  any    -> stop_reason=tool_use  tool=extract_metadata (or another tool)
  forced -> stop_reason=tool_use  tool=extract_metadata
  ----- forced first step, then auto -----
  call 1 (forced): extract_metadata {...}
  call 2 (auto): lookup_vendor {'vendor_name': 'Acme Supplies'}
  call 3 (auto): end_turn -> The invoice is from Acme Supplies (approved vendor)...
  ----- constrained tool -----
  load_document('https://evil.example.net/x.exe') -> validation error
  load_document('https://docs.example.com/invoice-1042.pdf') -> loaded

Cost: about 1–2 cents on Haiku 5.5.
"""

import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

DOCUMENT = ("INVOICE #1042\nFrom: Acme Supplies Ltd\nDate: 2026-12-02\n"
            "Total due: $1,250.00\nPayment terms: 30 days")

tools = [
    {
        "name": "extract_metadata",
        "description": "Extracts the basic facts from ONE document: type, sender, date, total. "
                       "Use FIRST on any new document.",
        "input_schema": {
            "type": "object",
            "properties": {
                "doc_type": {"type": "string"},
                "sender": {"type": "string"},
                "date": {"type": "string", "description": "ISO date, e.g. 2026-12-02"},
                "total": {"type": "number"},
            },
            "required": ["doc_type", "sender"],
        },
    },
    {
        "name": "lookup_vendor",
        "description": "Checks whether a vendor is on the approved-vendor list. Use after "
                       "extract_metadata when the document is an invoice.",
        "input_schema": {"type": "object", "properties": {"vendor_name": {"type": "string"}},
                         "required": ["vendor_name"]},
    },
]


def lookup_vendor(vendor_name: str) -> dict:
    return {"vendor": vendor_name, "approved": "acme" in vendor_name.lower()}


# ---- NEW IN THIS LESSON: part 1 — the three settings -------------------------------
def compare_settings() -> None:
    messages = [{"role": "user", "content": f"Here is a document:\n{DOCUMENT}"}]
    settings = {
        "auto": {"type": "auto"},                                  # may answer in text
        "any": {"type": "any"},                                    # must call SOME tool
        "forced": {"type": "tool", "name": "extract_metadata"},    # must call THIS tool
    }
    for label, choice in settings.items():
        r = client.messages.create(model=MODEL, max_tokens=500, tools=tools,
                                   messages=messages, tool_choice=choice)
        tool = next((b.name for b in r.content if b.type == "tool_use"), None)
        print(f"{label:6} -> stop_reason={r.stop_reason}  tool={tool}")


# ---- NEW IN THIS LESSON: part 2 — force the first step, then let go ------------------
def forced_then_auto() -> None:
    print("----- forced first step, then auto -----")
    messages = [{"role": "user", "content": f"Process this document:\n{DOCUMENT}"}]
    choice = {"type": "tool", "name": "extract_metadata"}          # call 1: forced
    for call in range(1, 6):
        r = client.messages.create(model=MODEL, max_tokens=500, tools=tools,
                                   messages=messages, tool_choice=choice)
        messages.append({"role": "assistant", "content": r.content})
        label = "forced" if choice["type"] == "tool" else "auto"
        if r.stop_reason == "end_turn":
            print(f"call {call} ({label}): end_turn ->",
                  "".join(b.text for b in r.content if b.type == "text"))
            return
        results = []
        for b in r.content:
            if b.type == "tool_use":
                print(f"call {call} ({label}): {b.name} {b.input}")
                # extract_metadata's "result" is simply its input: the extracted facts
                out = lookup_vendor(**b.input) if b.name == "lookup_vendor" else {"saved": b.input}
                results.append({"type": "tool_result", "tool_use_id": b.id, "content": json.dumps(out)})
        messages.append({"role": "user", "content": results})
        choice = {"type": "auto"}                                  # calls 2+: Claude chooses
    print("stopped after 5 calls")


# ---- NEW IN THIS LESSON: part 3 — a constrained tool --------------------------------
def download(url: str) -> str:
    return f"(contents of {url})"   # fake download


def load_document(url: str) -> dict:
    """Loads a document from an approved source only."""
    allowed = (".pdf", ".docx", ".txt")
    if not url.startswith("https://docs.example.com/") or not url.endswith(allowed):
        return {"errorCategory": "validation", "isRetryable": False,    # same URL will always fail
                "message": "Only PDF, DOCX or TXT documents from docs.example.com can be loaded."}
    return {"text": download(url)}
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    compare_settings()
    forced_then_auto()
    print("----- constrained tool -----")
    for url in ["https://evil.example.net/x.exe", "https://docs.example.com/invoice-1042.pdf"]:
        result = load_document(url)
        print(f"load_document({url!r}) ->", "validation error" if "errorCategory" in result else "loaded")

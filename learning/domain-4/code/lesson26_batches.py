"""
Lesson 26 (full file): The Message Batches API

HOW THIS WORKS (plain language)
-------------------------------
The analogy
  Dropping a bag of laundry at a service wash: it's half the price of doing it
  while you wait, but you collect it later, and the clothes come back in any
  order, so each item needs a name tag. That's the Message Batches API.

The file in 3 parts
  1. build_requests(): one request per document, each with a custom_id (the name tag).
  2. submit(): creates the batch and saves its id to a file, then exits. You don't
     sit and wait.
  3. collect(): run later. If the batch hasn't ended it prints the counts and stops.
     If it has, it matches every result to its document BY custom_id (results can
     arrive in any order) and lists the failed ids, so only those are resubmitted.

What happens when it runs
  `python lesson26_batches.py submit`, then a few minutes later
  `python lesson26_batches.py collect`. Small batches usually finish in minutes,
  but the API allows up to 24 hours.

Remember for the exam
  - Batches: 50% cheaper, up to 24 hours, no latency guarantee.
  - Good for overnight or weekly jobs. Bad for anything a person or a pre-merge
    check is waiting on.
  - Plan the submission schedule from the deadline: wait before submitting plus
    up to 24 hours of processing must fit.
  - Match by custom_id, and resubmit only the failures.

Run (two steps, because results come later)
  python lesson26_batches.py submit      # sends the batch, saves its id to batch_id.txt
  python lesson26_batches.py collect     # checks status; when ended, prints results + failures

Expected output (wording will vary)
  $ python lesson26_batches.py submit
  submitted: msgbatch_01... (3 requests). Run 'collect' in a few minutes.
  $ python lesson26_batches.py collect
  status: in_progress (succeeded 0, errored 0, processing 3) -> try again later
  $ python lesson26_batches.py collect
  status: ended
  inv-001  succeeded  {'invoice_number': 'INV-2041', 'vendor': 'Northwind Software Pvt Ltd', ...}
  inv-002  succeeded  {...}
  inv-003  succeeded  {...}
  resubmit: []

Cost: half the normal price; well under a cent here.
"""

import pathlib
import sys

import anthropic

from lesson24_structured_output import extract_invoice   # the same schema as Lesson 24
from sample_data import BATCH_DOCS

client = anthropic.Anthropic()
ID_FILE = pathlib.Path(__file__).with_name("batch_id.txt")


# ---- NEW IN THIS LESSON: one request per document, tagged with custom_id -------------
def build_requests(docs: dict[str, str]) -> list[dict]:
    return [
        {
            "custom_id": doc_id,                       # your tag, to match results later
            "params": {                                # exactly what messages.create takes
                "model": "claude-haiku-5-5",
                "max_tokens": 1000,
                "tools": [extract_invoice],
                "tool_choice": {"type": "tool", "name": "extract_invoice"},
                "messages": [{"role": "user", "content": f"Extract this invoice:\n\n{text}"}],
            },
        }
        for doc_id, text in docs.items()
    ]


def submit(docs: dict[str, str]) -> None:
    batch = client.messages.batches.create(requests=build_requests(docs))
    ID_FILE.write_text(batch.id)
    print(f"submitted: {batch.id} ({len(docs)} requests). Run 'collect' in a few minutes.")


def collect() -> None:
    batch_id = ID_FILE.read_text().strip()
    batch = client.messages.batches.retrieve(batch_id)
    counts = batch.request_counts
    if batch.processing_status != "ended":
        print(f"status: {batch.processing_status} (succeeded {counts.succeeded}, errored "
              f"{counts.errored}, processing {counts.processing}) -> try again later")
        return

    print("status: ended")
    failed = []
    for entry in client.messages.batches.results(batch_id):      # any order: match by custom_id
        if entry.result.type == "succeeded":
            message = entry.result.message
            data = next(b.input for b in message.content if b.type == "tool_use")
            print(f"{entry.custom_id}  succeeded  {data}")
        else:                                                    # errored / canceled / expired
            print(f"{entry.custom_id}  {entry.result.type}")
            failed.append(entry.custom_id)                       # only these go again
    print("resubmit:", failed)
    if failed:
        submit({doc_id: BATCH_DOCS[doc_id] for doc_id in failed})   # change them first if needed
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step == "submit":
        submit(BATCH_DOCS)
    elif step == "collect":
        collect()
    else:
        print("usage: python lesson26_batches.py submit | collect")

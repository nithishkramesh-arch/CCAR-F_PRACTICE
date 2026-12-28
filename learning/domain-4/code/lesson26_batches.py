"""
Lesson 26 (full file): The Message Batches API

What it shows
  1. SUBMIT many requests in one batch, each tagged with your own custom_id.
  2. LATER (batches can take up to 24 hours; small ones usually finish in minutes),
     collect the results and match them back by custom_id. Order is NOT guaranteed.
  3. Resubmit ONLY the failed custom_ids.
  Batches cost 50% less but have no latency guarantee, so use them for work that can
  wait (overnight reports), never for a user who is waiting.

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

"""
Lesson 31 (full file): crash recovery with a manifest, plus a scratchpad

What it shows
  A long multi-agent job saves its progress OUTSIDE the conversation:
    manifest.json   -> which agents are done / running, and where each saved its state
    state/*.json    -> each agent's own saved state
    notes/scratchpad.md -> key findings, so a new session (or /compact) doesn't lose them
  On restart, the coordinator reads the manifest, SKIPS finished agents, and INJECTS each
  unfinished agent's saved state into its prompt, so it continues instead of starting over.

  This file builds the restart prompts and prints them (no API call), so you can see
  exactly what each agent would be given. Pass --run to actually send them to Claude.

Run (from this folder)
  python resume_coordinator.py          # show the restart plan and prompts
  python resume_coordinator.py --run    # also send the unfinished agents' prompts

Expected output
  mapper   : done    -> skipped
  test_gen : running -> resuming from refunds.py
  ----- prompt for test_gen -----
  You are resuming job 'add-tests-billing' after a restart. Do NOT redo finished work.
  Your saved state: {"done": ["limits.py"], "in_progress": "refunds.py", ...}
  Key findings so far (scratchpad): ...
"""

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent


# ---- NEW IN THIS LESSON: read the manifest, skip done work, inject saved state --------
def restart_plan() -> dict[str, str]:
    manifest = json.loads((HERE / "manifest.json").read_text())
    scratchpad = (HERE / "notes" / "scratchpad.md").read_text()
    prompts = {}
    for name, info in manifest["agents"].items():
        if info["status"] == "done":
            print(f"{name:9}: done    -> skipped")
            continue
        state = json.loads((HERE / info["state_file"]).read_text())
        print(f"{name:9}: {info['status']} -> resuming from {info.get('last_item', 'the start')}")
        prompts[name] = (
            f"You are resuming job '{manifest['job']}' after a restart. Do NOT redo finished work.\n"
            f"Your saved state: {json.dumps(state)}\n"
            f"Key findings so far (scratchpad):\n{scratchpad}\n"
            f"Continue with '{state.get('in_progress')}', then the remaining items. "
            "After each item, say what to write to your state file."
        )
    return prompts
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    prompts = restart_plan()
    for name, prompt in prompts.items():
        print(f"----- prompt for {name} -----\n{prompt}")
    if "--run" in sys.argv:
        import anthropic
        client = anthropic.Anthropic()
        for name, prompt in prompts.items():
            r = client.messages.create(model="claude-haiku-5-5", max_tokens=800,
                                       messages=[{"role": "user", "content": prompt}])
            print(f"----- {name} replies -----")
            print("".join(b.text for b in r.content if b.type == "text"))

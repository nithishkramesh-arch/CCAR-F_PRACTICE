"""
Lesson 15 (full file): tracing a function through a wrapper module

What it shows
  Claude Code's built-in tools are used by Claude, not called by you. This script does
  by hand the two-step method Claude should follow, so you can see why it matters:
    1. READ the wrapper (billing/__init__.py) and list EVERY name it exports for the function
    2. GREP for each name across the codebase
  Grepping only for "process_refund" finds 1 caller and misses 2.

Run (no API key needed, from this folder)
  python trace_aliases.py

Expected output
  Naive grep for 'process_refund' finds callers in: ['checkout.py']
  Names exported by billing/__init__.py: ['issue_refund', 'process_refund', 'refund_order']
  Full search finds callers in: ['admin_tools.py', 'checkout.py', 'support_desk.py']
  Missed by the naive search: ['admin_tools.py', 'support_desk.py']

Try it in Claude Code: run `claude --tools "Read,Grep,Glob"` in this folder (on Linux, Grep
and Glob aren't in the default tool set) and ask
  "Find every caller of process_refund, including through aliases".
Watch it Read billing/__init__.py, then Grep for each name.
"""

import pathlib
import re

HERE = pathlib.Path(__file__).parent
CALLER_FILES = [p for p in HERE.glob("*.py") if p.name != "trace_aliases.py"]


def grep(name: str) -> set[str]:
    """Like the Grep tool: which files mention `name` as a call?"""
    pattern = re.compile(rf"\b{re.escape(name)}\(")
    return {p.name for p in CALLER_FILES if pattern.search(p.read_text())}


# ---- NEW IN THIS LESSON: Read the wrapper first, then Grep every exported name -------
def exported_names(wrapper: pathlib.Path, function: str) -> set[str]:
    """Like the Read tool + your reasoning: every name the wrapper exports for `function`."""
    names = set()
    for line in wrapper.read_text().splitlines():
        m = re.match(rf"from \.\w+ import {function}(?: as (\w+))?$", line.strip())
        if m:
            names.add(m.group(1) or function)
    return names
# ---- END NEW ---------------------------------------------------------------------


if __name__ == "__main__":
    naive = grep("process_refund")
    print("Naive grep for 'process_refund' finds callers in:", sorted(naive))

    names = exported_names(HERE / "billing" / "__init__.py", "process_refund")
    print("Names exported by billing/__init__.py:", sorted(names))

    full = set().union(*(grep(n) for n in names))
    print("Full search finds callers in:", sorted(full))
    print("Missed by the naive search:", sorted(full - naive))

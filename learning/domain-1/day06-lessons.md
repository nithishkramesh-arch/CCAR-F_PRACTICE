# Day 6 (Tue Dec 29): Lessons

Questions for today: [Day 6 questions](day06-questions.md)

**Contents**

- [Lesson 9: Fixed steps vs adaptive steps](#lesson-9-fixed-steps-vs-adaptive-steps)
- [Lesson 10: Pausing, resuming and forking sessions](#lesson-10-pausing-resuming-and-forking-sessions)

## Lesson 9: Fixed steps vs adaptive steps
*Exam task 1.6 · Domain 1*

### 1. The idea

If you know the steps before you start, run them as a fixed chain; if each step depends on what the last one found, let the agent plan as it goes.

### 2. The analogy

**A car service** follows the same checklist every time: oil, brakes, tyres, lights. Nobody needs to think about the order. That’s a **fixed chain**.

**A detective** can’t plan the whole case on day one. Each clue decides the next move: a receipt leads to a shop, the shop leads to a witness. That’s **adaptive decomposition**.

Use the checklist for predictable work, and the detective for open-ended investigation.

### 3. The picture

**Fixed chain, reviewing a 14-file pull request:**

1. Pass 1: review file 1 alone for local issues.
2. Pass 2: review file 2 alone. Repeat for all 14 files.
3. Final pass: one **integration** review of how the files work together (data passed between them).

**Adaptive, “add tests to a legacy codebase”:**

1. Map the structure first.
2. Find the high-impact areas, such as payment code with no tests.
3. Write a prioritised plan.
4. Start work, and **change the plan** when a new dependency turns up.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Prompt chaining** | A fixed sequence of focused calls, each doing one step |
| **Dynamic decomposition** | The agent creates new subtasks based on what it discovers |
| **Pass** | One focused review run over part of the work |
| **Integration pass** | A review of how separate parts connect, such as data flowing between files |
| **Attention dilution** | When too much input at once makes the model look at each part less carefully |

### 5. Tiny code

A fixed chain for code review: one focused pass per file, then one integration pass. Save as `exercise-2-claude-code/lesson9.py`.

````python
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

def ask(prompt: str) -> str:
    r = client.messages.create(
        model=MODEL, max_tokens=800, messages=[{"role": "user", "content": prompt}]
    )
    return "".join(b.text for b in r.content if b.type == "text")

def review_pull_request(files: dict[str, str]) -> str:
    # Step 1: one focused pass per file, so every file gets full attention
    local_findings = {}
    for name, code in files.items():
        local_findings[name] = ask(
            f"Review ONLY this file for bugs and security issues.\n"
            f"File: {name}\n```\n{code}\n```"
        )

    # Step 2: one integration pass, focused on how the files connect
    summary = "\n\n".join(f"## {n}\n{f}" for n, f in local_findings.items())
    integration = ask(
        "These are per-file review notes. Look ONLY for problems BETWEEN files: "
        "data passed in the wrong shape, mismatched function signatures, "
        f"inconsistent error handling.\n\n{summary}"
    )
    return summary + "\n\n## Cross-file issues\n" + integration
````

**Why this beats one big review:** in one pass over 14 files, some files get deep comments, some get none, and the same pattern can be flagged in one file but approved in another. Focused passes give each file the same depth.

**Full runnable file:** [lesson09_prompt_chaining.py](code/lesson09_prompt_chaining.py) the two-step review with three sample files that contain planted bugs.

### 6. Exam tips

- **Predictable, multi-part work** (reviews, checklists) → prompt chaining.
- **Open-ended investigation** (“add tests”, “find why this fails”) → dynamic decomposition: map, prioritise, adapt.
- **Large reviews** → per-file passes plus a separate integration pass.

### Next

Now answer the [Lesson 9 questions](day06-questions.md#lesson-9-questions).

## Lesson 10: Pausing, resuming and forking sessions
*Exam task 1.7 · Domain 1*

### 1. The idea

A session is a saved conversation you can come back to: **resume** it if what it knew is still true, **fork** it to try two approaches from the same starting point, and **start fresh with a summary** if the code has changed so much that its old findings are out of date.

### 2. The analogy

A saved video game.

- **Resume:** nothing changed since you saved, so load the save and carry on.
- **Resume and tell it what changed:** the game got a small patch to two levels. Load the save, but replay just those two levels.
- **Fork:** copy your save into two slots, and try the sneaky route in one and the fighting route in the other. Neither affects the other's *story*. (But you share one game world: see the caveat below.)
- **Start fresh with notes:** the game was rebuilt. Your save describes a world that no longer exists, so start a new game, bringing a page of notes on what you learned.

### 3. The picture

Which one to choose:

| Situation | Do this |
| --- | --- |
| Nothing important changed since the last session | **Resume** the named session |
| A few files changed | **Resume**, and tell the agent exactly which files changed, so it re-checks only those |
| Many files changed; the old tool results are stale | **Start fresh** and paste in a structured summary of the key findings |
| You want to compare two approaches from one analysis | **Fork** the session |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Session** | A saved conversation, including the tool results it collected |
| **Named session** | A session you gave a name to, so you can find it again |
| **--resume** | Claude Code option to continue a session by name |
| **fork\_session** | Agent SDK option to copy a session's **conversation** into a new branch. Files on disk are shared, not copied |
| **Stale tool results** | Old file contents or data in the history that no longer match reality |
| **Structured summary** | A short, organised note of key findings, used to start a fresh session |

### 5. Tiny code

**Resume a named session in Claude Code** (in your codespace terminal):

```bash
claude --resume refund-flow-investigation
```

**Tell a resumed session what changed,** instead of making it re-read everything:

```text
Since our last session, only these files changed:
- billing/refunds.py: refund limit moved to config
- billing/config.py: new REFUND_LIMIT setting
Re-check these two files. Everything else is unchanged.
```

**Fork in the Agent SDK:** two independent branches from one analysis.

```python
from claude_agent_sdk import ClaudeAgentOptions

# baseline_session_id comes from the session that analysed the codebase
unit_tests_branch = ClaudeAgentOptions(resume=baseline_session_id, fork_session=True)
integration_branch = ClaudeAgentOptions(resume=baseline_session_id, fork_session=True)
# Each branch continues from the same analysis; neither changes the other's conversation.
# File edits are NOT isolated: both branches see the same files on disk.
```

**Caveat: forks branch the conversation, not the filesystem.** If both branches edit files in the same folder, their edits land in the same files. For two real coding attempts, give each branch its own git worktree (or checkpoint and restore files between attempts).

**A structured summary for a fresh start:**

```text
Key findings from the earlier investigation (as of Dec 22):
- Refunds are processed in billing/refunds.py -> process_refund()
- Limit check is missing for partial refunds (bug confirmed)
- Tests exist only for full refunds: tests/test_refunds.py
Open question: does the nightly job also call process_refund()?
```

**Full runnable file:** [lesson10_sessions_sdk.py](code/lesson10_sessions_sdk.py) capturing a session ID, forking it twice, then resuming the original.

### 6. Exam tips

- Resume when the old context is **mostly still valid**.
- When resuming after changes, **name the changed files**. Don’t make it re-explore everything.
- When old tool results are **stale**, a fresh session with a structured summary is more reliable than resuming.
- **Fork** to explore different approaches from one shared baseline without them affecting each other.

### Next

Now answer the [Lesson 10 questions](day06-questions.md#lesson-10-questions).

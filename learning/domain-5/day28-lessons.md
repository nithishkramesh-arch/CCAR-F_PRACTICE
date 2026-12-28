# Day 28 (Thu Jan 28): Lessons

Questions for today: [Day 28 questions](day28-questions.md)

**Contents**

- [Lesson 30: Passing errors up through a multi-agent system](#lesson-30-passing-errors-up-through-a-multi-agent-system)
- [Lesson 31: Context in big codebases and long sessions](#lesson-31-context-in-big-codebases-and-long-sessions)

## Lesson 30: Passing errors up through a multi-agent system

*Exam task 5.3 · Domain 5*

### 1. The idea

When a helper agent fails, it should first try to recover by itself, and if it can't, tell the coordinator **what failed, what it tried, what it did get, and what might work instead**. It must never hide the failure, and one failure shouldn't stop the whole job.

### 2. The analogy

A team of researchers, one of whom can't get into the archive. A bad researcher says either nothing (and the report silently has a hole), or "**archive unavailable**" (no detail), or panics and cancels the whole project. A good researcher tries the side door first. If that fails too, they report: "Archive closed until Monday. I searched for X. I found 3 of the 10 documents in the online catalogue. The university library may have the rest." The lead can now decide.

### 3. The picture

```mermaid
flowchart TB
    T["Helper hits a timeout"] --> L{"Can it recover<br/>locally? (retry)"}
    L -- yes --> OK["Continue normally"]
    L -- no --> E["Report to coordinator:<br/>failure type, query tried,<br/>partial results, alternatives"]
    E --> C["Coordinator decides:<br/>retry differently, try another source,<br/>or continue with partial results"]
    C --> R["Final report marks<br/>coverage gaps"]
```

**Two anti-patterns:** returning an empty result as success (the failure disappears), and letting one error kill the whole workflow (everything is lost).

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Error propagation** | How failures travel from helpers up to the coordinator |
| **Structured error context** | Failure type, attempted query, partial results, possible alternatives |
| **Partial results** | Whatever the helper did get before failing |
| **Silent suppression** | Hiding an error by returning empty data as success |
| **Coverage annotation** | A note in the final output saying which areas are well supported and which have gaps |

### 5. Tiny code

What a helper returns when it can't recover:

```json
{
  "status": "partial_failure",
  "failure_type": "timeout",
  "attempted": "search: AI adoption in Indian film studios 2025-2026",
  "retries": 2,
  "partial_results": [
    {"claim": "Two major studios use AI for dubbing", "source": "https://example.com/a", "date": "2026-03-04"}
  ],
  "alternatives": ["search trade publications only", "use the document-analysis helper on the 2026 industry report"]
}
```

And how the final report marks gaps:

```text
Coverage: Music, publishing: well supported (6 sources each).
Film: LIMITED: web search timed out; based on 1 source. Treat as provisional.
```

**Full runnable file:** [lesson30_error_propagation.py](code/lesson30_error_propagation.py) a helper that retries locally, then returns this exact partial-failure report, and a final report with coverage notes.

### 6. Exam tips

- Structured error context (type, attempt, partial results, alternatives) enables smart coordinator recovery.
- Distinguish access failures (retry decisions needed) from valid empty results (a successful query with no matches).
- Generic statuses like "search unavailable" hide what the coordinator needs.
- Silent suppression and terminating the whole workflow are both anti-patterns.
- Helpers recover locally from transient failures and propagate only what they can't fix.
- Synthesis output carries coverage annotations: well supported vs gaps.

## Lesson 31: Context in big codebases and long sessions

*Exam task 5.4 · Domain 5*

### 1. The idea

During long exploration of a large codebase, Claude's answers drift as the context fills up, so write key findings to a scratchpad file, send verbose searching to subagents, summarise between phases, and save state so work can resume after a crash.

### 2. The analogy

Exploring a huge old house to make a floor plan. Halfway through, you start mixing up rooms ("wasn't the boiler in the cellar?"). So you **sketch the plan on paper as you go** (scratchpad), send a helper to check the attic and report back in one sentence (subagent), and at the end of each floor you write a summary before starting the next (phase summary). If you're interrupted, the sketch lets you or anyone else pick up exactly where you left off (state manifest).

### 3. The picture

| Symptom or risk | Technique |
| --- | --- |
| Answers drift; Claude mentions "typical patterns" instead of the specific classes it found earlier | **Scratchpad file** of key findings; refer back to it |
| Discovery output floods the main context | **Subagents** answer specific questions ("find all test files") and return summaries |
| Moving from one exploration phase to the next | **Summarise** findings, then inject the summary into the next phase's helpers |
| A crash halfway through a multi-agent job | Each agent **exports its state** to a known place; the coordinator loads a **manifest** on resume |
| Context full of old discovery output | **`/compact`** in Claude Code to condense it |

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Context degradation** | Answers getting vaguer or inconsistent as a session grows long |
| **Scratchpad file** | A file where the agent records key findings to re-read later |
| **Manifest** | A file listing each agent's saved state and where it is |
| **Crash recovery** | Resuming work from saved state after a failure |
| **`/compact`** | Claude Code command that **summarises** the conversation to free context. Because it summarises, exact details can be lost: save key findings to the scratchpad first, or tell it what to keep (`/compact keep the class names and open questions`) |

### 5. Tiny code

A scratchpad the agent maintains (e.g. `notes/scratchpad.md`, written by Claude Code during exploration):

```markdown
# Refund flow: key findings
- Entry point: billing/refunds.py -> process_refund()
- Limit check: billing/limits.py -> check_limit() (partial refunds NOT checked: bug)
- Callers: api/refunds_view.py, jobs/nightly_refunds.py
- Open question: does jobs/nightly_refunds.py skip check_limit()?
```

A crash-recovery manifest:

```json
{
  "job": "add-tests-billing",
  "agents": {
    "mapper":   {"status": "done",    "state_file": "state/mapper.json"},
    "test_gen": {"status": "running", "state_file": "state/test_gen.json", "last_item": "refunds.py"}
  }
}
```

On restart, the coordinator reads the manifest, skips finished agents and injects each unfinished agent's saved state into its prompt.

**Full example folder:** [lesson31_context/](code/lesson31_context/) the scratchpad, the manifest, saved agent state, and a coordinator that builds restart prompts from them.

### 6. Exam tips

- Long sessions degrade: inconsistent answers, vague "typical patterns". Counter with scratchpad files.
- Delegate specific investigations to subagents; keep the main agent on high-level coordination.
- Summarise each phase before spawning helpers for the next, and inject the summary.
- Crash recovery: structured state exports plus a manifest the coordinator loads on resume.
- `/compact` reduces context use in long exploration sessions.

### Next

Now answer the [Day 28 questions](day28-questions.md).

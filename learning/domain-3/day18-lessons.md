# Day 18 (Thu Jan 14): Lessons

Questions for today: [Day 18 questions](day18-questions.md)

**Contents**

- [Lesson 21: Claude Code in CI/CD pipelines](#lesson-21-claude-code-in-cicd-pipelines)

## Lesson 21: Claude Code in CI/CD pipelines

*Exam task 3.6 · Domain 3*

### 1. The idea

In a pipeline nobody is there to type, so Claude Code must run non-interactively (`-p`), return machine-readable results (`--output-format json`, `--json-schema`), stay within turn and budget limits, and review code with a **fresh** instance, not the one that wrote it.

### 2. The analogy

A night-shift quality inspector in a factory.

- Nobody is around to answer questions, so the inspector's instructions must be complete upfront (`-p` with a full prompt, and CLAUDE.md for standards).
- The report goes into a computer system, so it must use the standard form, not a handwritten letter (JSON with a schema).
- The inspector has a time limit and a budget (`--max-turns`, `--max-budget-usd`).
- **Nobody inspects their own work**: the worker who built the part is the worst person to check it. A different inspector catches more (an independent review instance).
- The inspector's notes from last night say what was already reported, so they don't report the same scratch twice.

### 3. The picture

```mermaid
flowchart LR
    PR["Pull request<br/>opened or updated"] --> CI["CI job runs<br/>claude -p ..."]
    CI --> J["JSON findings<br/>matching a schema"]
    J --> C["Script posts<br/>inline PR comments"]
```

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **`-p` / `--print`** | Non-interactive mode: process the prompt, print the result, exit. Without it a CI job hangs waiting for input |
| **`--output-format json`** | Output as JSON instead of chat text |
| **`--json-schema`** | Makes the output follow a JSON schema you provide |
| **`--max-turns`** | Caps the number of agentic turns in the run |
| **`--max-budget-usd`** | Caps how much the run may spend |
| **`--system-prompt`** | **Replaces** the default system prompt |
| **`--append-system-prompt`** | **Adds** to the default system prompt, keeping it |
| **REVIEW.md** | Repository instructions used only for code review: what to flag and what to skip |
| **Session context isolation** | Reviewing with a separate instance that didn't write the code |

### 5. Tiny code

**A CI review step** (e.g. inside a GitHub Actions job):

```bash
claude -p "Review the changes in this pull request for bugs and security issues. \
Report only new or still-unaddressed issues; previous findings are in prior_findings.json." \
  --output-format json \
  --json-schema '{"type":"object","properties":{"findings":{"type":"array","items":{"type":"object","properties":{"file":{"type":"string"},"line":{"type":"integer"},"severity":{"type":"string","enum":["high","medium","low"]},"issue":{"type":"string"},"fix":{"type":"string"}},"required":["file","line","severity","issue"]}}},"required":["findings"]}' \
  --max-turns 15 \
  --max-budget-usd 2 \
  --append-system-prompt "Follow REVIEW.md. Skip pure style issues."
```

A small script then reads `findings` and posts each as an inline comment on the PR.

**What makes the review good:**

- **CLAUDE.md** documents testing standards, available fixtures and review criteria, so the CI instance has project context.
- **REVIEW.md** tunes what review flags and skips, e.g. "flag missing input validation; ignore import order".
- **Prior findings** are included when re-reviewing after new commits, with an instruction to report only new or still-unaddressed issues. No duplicate comments.
- **Existing test files** are given as context when generating tests, so Claude doesn't suggest scenarios already covered.
- **A separate review instance**: the session that generated the code keeps its own reasoning and is less likely to question it.

**Full example folder:** [lesson21_ci/](code/lesson21_ci/) the review script, schema, REVIEW.md, prior findings, the comment poster and a GitHub Actions workflow.

### 6. Exam tips

- CI job hangs waiting for input → add `-p`. (`CLAUDE_HEADLESS` and `--batch` are made-up options; `< /dev/null` is a hack.)
- `--output-format json` + `--json-schema` → machine-parseable findings for automated PR comments.
- `--max-turns` and `--max-budget-usd` stop a run that would loop or spend without limit.
- `--system-prompt` replaces; `--append-system-prompt` extends.
- REVIEW.md = review-only instructions. CLAUDE.md = project context for every run.
- Re-reviews: include prior findings, report only new or unaddressed issues.
- Test generation: provide existing tests to avoid duplicates; document standards and fixtures in CLAUDE.md.
- Self-review is weak: use an independent instance.

### Next

Now answer the [Lesson 21 questions](day18-questions.md#lesson-21-questions).

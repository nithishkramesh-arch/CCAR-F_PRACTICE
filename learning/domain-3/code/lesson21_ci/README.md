# Lesson 21: Claude Code in a CI pipeline, complete

## How this works (plain language)

**The analogy.** An automatic inspector on a production line. It runs on every new batch (every PR) without anyone sitting with it, fills in a fixed report form, and someone posts each finding where the workers will see it. It also has a time and spending limit, so it can't run all night.

**What happens on each PR:**
1. `claude_review.sh` runs `claude -p` (no interactive session) with the review instructions, the previous findings, a JSON schema, and turn and budget limits. The result is saved as `review.json`.
2. The CLI checks the output against `review_schema.json` and puts it under `structured_output`.
3. `post_findings.py` reads `structured_output.findings` and posts each one as an inline comment on the right line.
4. The workflow file runs these steps automatically.

| File | Job |
|---|---|
| [claude_review.sh](claude_review.sh) | The review step: `claude -p` with `--output-format json`, `--json-schema`, turn and budget limits. Saves `review.json`. |
| [review_schema.json](review_schema.json) | The shape every finding must have. The CLI checks the output against it and puts the result in `structured_output`. |
| [REVIEW.md](REVIEW.md) | Tunes what the review flags and skips. |
| [prior_findings.json](prior_findings.json) | Findings from the last run, so a re-review reports only new or still-open issues (no duplicate comments). |
| [post_findings.py](post_findings.py) | Reads `review.json` and posts each finding as an inline PR comment. |
| [.github/workflows/claude-review.yml](.github/workflows/claude-review.yml) | The GitHub Actions job that runs both on every PR. |

## Try it without a pull request

```bash
cd learning/domain-3/code/lesson21_ci
cp sample_review.json review.json
python post_findings.py          # dry run: prints the comments it would post
```

To run the real review locally (it uses your API key, at most $2 because of `--max-budget-usd`): `bash claude_review.sh`.

**Why it's built this way (exam points):**
- `-p` runs Claude Code non-interactively, which CI needs.
- `--json-schema` makes the output machine-readable, so a script can post comments.
- `--max-turns` and `--max-budget-usd` stop a runaway review.
- `--tools "Read,Grep,Glob"`: the reviewer only has read tools; it can't write files or run commands. (`--allowedTools` would only *pre-approve* those tools without removing the others.)
- The project's `CLAUDE.md` still loads in `-p` mode, which gives the CI run your testing standards and review criteria. (If you add `--bare` for faster startup, it doesn't load: pass the context explicitly, e.g. with `--append-system-prompt-file`.)
- Use a separate review run from the one that wrote the code: the writing session is less likely to question its own reasoning.

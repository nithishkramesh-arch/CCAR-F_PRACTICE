# Lesson 21: Claude Code in a CI pipeline, complete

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

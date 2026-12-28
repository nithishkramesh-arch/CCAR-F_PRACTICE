#!/usr/bin/env bash
# Lesson 21: the CI review step. Runs Claude Code non-interactively (-p) and saves
# schema-checked findings to review.json. Run locally too:  bash claude_review.sh
set -euo pipefail

# The diff to review: in a PR job, against the base branch; locally, against main.
BASE="${GITHUB_BASE_REF:-main}"
git diff "origin/$BASE...HEAD" 2>/dev/null > pr.diff || git diff "$BASE" > pr.diff

claude -p "Review the changes in this pull request (the diff is on stdin) for bugs and security issues. \
Report only new or still-unaddressed issues; previous findings are in prior_findings.json." \
  --output-format json \
  --json-schema "$(cat review_schema.json)" \
  --allowedTools "Read,Grep,Glob" \
  --max-turns 15 \
  --max-budget-usd 2 \
  --append-system-prompt "Follow REVIEW.md. Skip pure style issues." \
  < pr.diff > review.json

# The run can end without structured output (e.g. budget reached): fail loudly, don't post nothing.
jq -e '.is_error == false and has("structured_output")' review.json > /dev/null \
  || { echo "Review did not produce findings:"; jq -r '.result // .' review.json; exit 1; }

jq '.structured_output.findings | length' review.json | xargs echo "findings:"

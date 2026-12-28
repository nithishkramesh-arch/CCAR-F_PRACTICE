# Domain 3: complete example folders

Domain 3 is about configuring Claude Code, so most "code" here is configuration. Each folder is a small, complete project you can `cd` into and open with `claude`, with every file in its real location and a README saying what to try.

| Lesson | Folder | Try it with |
|---|---|---|
| 16 | [lesson16_claude_md/](lesson16_claude_md/) | `claude`, then `/memory` |
| 17 | [lesson17_commands_skills/](lesson17_commands_skills/) | `/review sample_app/`, `/analyze-codebase sample_app` |
| 18 | [lesson18_path_rules/](lesson18_path_rules/) | asking Claude to edit a test, a Terraform file, an app file |
| 19 | (no files: plan mode is a habit; follow the steps in the lesson) | Shift+Tab in `claude` |
| 20 | [lesson20_tdd/](lesson20_tdd/) | `pytest`, then fix with Claude Code |
| 21 | [lesson21_ci/](lesson21_ci/) | `python post_findings.py` (dry run), `bash claude_review.sh` |

Claude Code reads `.claude/` and `CLAUDE.md` from the folder you start it in, so always `cd` into the example folder first.

"""
Lesson 21: read the findings Claude produced and post each as an inline PR comment.

Run in CI after claude_review.sh. Locally (no GITHUB_TOKEN), it only prints what it
would post, so you can try it:  python post_findings.py

Expected local output
  [high] app/orders.py:12  Amount parsed from user input without validation
         fix: Check it's a positive number before charging
  (dry run: set GITHUB_TOKEN, GITHUB_REPOSITORY, PR_NUMBER and COMMIT_SHA to post)
"""

import json
import os
import pathlib
import urllib.request

review = json.loads(pathlib.Path("review.json").read_text())
findings = review.get("structured_output", {}).get("findings", [])

token = os.environ.get("GITHUB_TOKEN")
repo, pr, sha = (os.environ.get(k) for k in ("GITHUB_REPOSITORY", "PR_NUMBER", "COMMIT_SHA"))

for f in findings:
    body = f"**[{f['severity']}]** {f['issue']}" + (f"\n\nSuggested fix: {f['fix']}" if f.get("fix") else "")
    print(f"[{f['severity']}] {f['file']}:{f['line']}  {f['issue']}")
    if f.get("fix"):
        print(f"       fix: {f['fix']}")
    if token and repo and pr and sha:
        # GitHub REST API: create a review comment on one line of the PR diff
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/pulls/{pr}/comments",
            data=json.dumps({"body": body, "commit_id": sha, "path": f["file"],
                             "line": f["line"], "side": "RIGHT"}).encode(),
            headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
            method="POST",
        )
        urllib.request.urlopen(req)

if not (token and repo and pr and sha):
    print("(dry run: set GITHUB_TOKEN, GITHUB_REPOSITORY, PR_NUMBER and COMMIT_SHA to post)")

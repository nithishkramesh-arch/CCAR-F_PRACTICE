# Mock exam 2

**Fri Feb 5 · 60 questions · 120 minutes · one correct answer per question.** Don't open before Fri Feb 5.

Write your answers in `Notes/mock-2-answers.md`, then check them against [the answer key](mock-2-answers.md).

---

## Scenario A: customer support resolution agent

You're building a support agent with the Claude Agent SDK for a mobile phone network. It handles bill disputes, plan changes, roaming charges and account problems through custom MCP tools on a server registered as `support`: `get_customer`, `get_bill`, `apply_credit`, `change_plan` and `escalate_to_human`. The target is 80%+ first-contact resolution, while escalating the cases that truly need a person.

**Q1.** A customer writes: "I was charged roaming in France although I have the EU add-on, my new plan hasn't started, and your app logs me out every day." The agent credits the roaming charge, says "Glad I could help!" and ends. Two of the three problems were never looked at. What should change?

- **A.** Have the agent answer only the first issue in each reply, and ask the customer to send the remaining issues one at a time afterwards.
- **B.** Have the agent escalate every message that contains more than one issue, as those cases are too complex for it to handle reliably.
- **C.** Raise `max_tokens`, so that the agent's reply has enough room to mention all three of the issues.
- **D.** Have the agent list each issue, investigate all of them, in parallel where possible, and reply once covering every one.

**Q2.** The agent verifies the customer with `get_customer`, but logs show it occasionally applies a credit to a bill that belongs to a different account, when a customer mistypes their bill number. Credits can't easily be reversed. What is the most reliable safeguard?

- **A.** In code, refuse `apply_credit` unless the bill's account ID matches the verified customer, and return an error explaining the mismatch.
- **B.** Add few-shot examples to the system prompt showing the agent checking that each bill belongs to the verified customer before crediting it.
- **C.** Ask the customer to type their bill number twice, and only continue when the two numbers they typed match each other exactly.
- **D.** Instruct the agent in the system prompt to read the bill's account name back to the customer and wait before applying any credit.

**Q3.** You're deciding which of four rules to enforce with hooks and which to leave to the system prompt: (1) a friendly tone; (2) no credit above $100 without a manager; (3) offer the loyalty discount to customers who mention leaving; (4) never change a plan for an unverified customer. Which rules need hooks?

- **A.** Rules 1 and 3, because they are the ones the agent forgets most often, while rules 2 and 4 are clear enough to follow from the prompt.
- **B.** Only rule 2, because hooks are only for limits on amounts, while identity checks like rule 4 must be left to the system prompt instead.
- **C.** Rules 2 and 4, because they must hold every time and code can check them; rules 1 and 3 are judgement calls best left to the prompt.
- **D.** All four rules, because hooks are more reliable than prompts, so each rule the business cares about should be enforced in code.

**Q4.** `get_customer` returns the customer's full card number and date of birth along with their account details. The agent doesn't need either to do its job, and compliance says they must never appear in the agent's context or logs of its reasoning. What is the best way to achieve this?

- **A.** A PreToolUse hook on `mcp__support__get_customer` that denies the call whenever the customer's account has a card on file.
- **B.** A PostToolUse hook on `mcp__support__get_customer` that removes those fields and returns the cleaned result as `updatedToolOutput`.
- **C.** A system-prompt instruction telling the agent never to repeat a card number or date of birth in any of its replies to the customer.
- **D.** A PostToolUse hook that adds `additionalContext` warning the agent that the result contains sensitive fields it must not use.

**Q5.** In about 2% of conversations the agent's reply ends mid-sentence, and your loop treats it as the final answer. Logs show `stop_reason` is `max_tokens` on these responses. How should the loop handle this?

- **A.** Treat `max_tokens` the same way as `end_turn`, since the reply is mostly complete, and add "..." at the end of the cut-off text.
- **B.** Ask Claude in the system prompt to keep each reply under 100 words, so no response is ever long enough to be cut off.
- **C.** Treat `max_tokens` as an incomplete response, raising the limit or continuing the response, and never show it to the customer as a final answer.
- **D.** Treat `max_tokens` as a tool request, and run any tools that are mentioned in the partial text before calling Claude again.

**Q6.** For complex bill disputes, the agent hands a 12-month usage analysis to an `analyst` subagent with the brief "Analyse this customer's usage." The analyst returns a generic usage summary that never mentions the disputed roaming charges. What should the brief include?

- **A.** A request for a longer, more detailed analysis, so the summary is more likely to include the roaming charges this time.
- **B.** The verified customer ID, the disputed charges and dates, and the exact question to answer, which is whether the usage supports each charge.
- **C.** The full transcript of the customer conversation so far, with an instruction asking the analyst to work out from it what kind of analysis is needed.
- **D.** Nothing more, but the analyst should be given every tool the main agent has, so it can find the dispute details for itself.

**Q7.** A customer's dispute was paused yesterday while the agent waited for the billing team to confirm a charge. You stored the session ID. Nothing in the account has changed since, and the customer replies today with "any news?". What is the best approach?

- **A.** Start a new session, and paste the full transcript of yesterday's session into the first user message to restore its context.
- **B.** Resume the stored session, so the agent continues with the full context of the dispute, and check for the billing team's reply.
- **C.** Start a new session with no context, and ask the customer to explain the dispute again from the start so that the details are fresh.
- **D.** Start a new session and pass in a summary of yesterday's conversation, because stored sessions go stale overnight.

**Q8.** `get_bill` takes a `bill_id`. Customers write bill numbers as "#B-2210", "bill 2210" or "B2210", and the agent passes them through as written, so about a third of calls fail with "bill not found". The real format is `B-2210`. The description says only "Gets a bill by ID". What is the most effective first step?

- **A.** Add a retry wrapper that calls `get_bill` again with three or four common variants of the number until one of the variants succeeds.
- **B.** Add few-shot examples to the system prompt showing the agent turning customer phrasings of bill numbers into calls to other tools.
- **C.** Put the exact input format and an example in the description and schema, so numbers are normalised to `B-2210`.
- **D.** Ask customers at the start of each chat to type their bill number exactly as printed on the bill, before the agent tries anything.

**Q9.** Support agents may not view the payment details of business accounts. When the agent calls `get_bill` for a business account, the tool currently returns "Error: request failed", and the agent retries several times before giving up. What should the tool return?

- **A.** An empty successful result for business accounts, so that no payment details can ever reach the agent's context.
- **B.** A generic `isError` result with the text "Operation failed", so the agent knows the call didn't succeed and retries it.
- **C.** An error result with a transient category and `isRetryable: true`, so the agent tries again later in case access is granted by then.
- **D.** An error result with a permission category and `isRetryable: false`, explaining that business payment details need the billing team.

**Q10.** The triage agent sends every "what's my current balance?" question to the billing subagent, which takes 20–30 seconds per round trip. These questions are a third of all traffic and need one read-only lookup. Complex billing investigations should stay with the subagent. What is the best change?

- **A.** Continue routing balance questions to the subagent, but switch the subagent to a smaller model so that each round trip finishes a little faster.
- **B.** Give the triage agent a small, read-only `get_balance` tool for this frequent need, and keep complex billing work with the billing subagent.
- **C.** Give the triage agent every billing tool the subagent has, so that it can answer any billing question without delegating anything to the subagent.
- **D.** Merge the billing subagent into the triage agent, so there are no round trips at all and one agent handles each kind of question.

**Q11.** Your prompt for each turn is built as: system prompt, then a long block of account history, then the key facts of the case (amounts, dates, bill IDs), then the conversation. In long cases the agent misses key facts more often. What change is most likely to help?

- **A.** Remove the case facts block, since the same facts appear somewhere in the account history and conversation anyway.
- **B.** Retain the order, but wrap the case facts in XML tags so the model can tell them apart from the account history.
- **C.** Switch to a model with a larger context window, so that the long account history no longer crowds out the case facts.
- **D.** Put the key case facts at the start of the input, since material in the middle of a long input is easier to miss, and trim the account history.

**Q12.** A customer writes angrily: "This is the third time I've been overcharged for roaming. Sort it out." The charge is a standard error with a documented fix that the agent can apply itself. The agent currently escalates any message with strong negative sentiment. What should it do?

- **A.** Acknowledge the frustration and apply the documented correction, explain what was done, and escalate only if the customer still wants a person.
- **B.** Apply the fix without acknowledging the frustration, since tone doesn't change what the correct action is.
- **C.** Escalate straight away, since an angry customer needs a human and the agent risks making the situation worse.
- **D.** Run a sentiment classifier first, and escalate every message it scores as angry straight to a human agent.

**Q13.** On some cases the agent loops: it re-checks the same bill, re-applies the same diagnosis and asks the customer the same question three or four times, without making progress. What should its instructions say about this?

- **A.** Ask the customer to describe the problem again from the beginning, in case they explained it badly the first time.
- **B.** Close the case with a polite message saying the issue could not be solved, and suggest that the customer contacts support again later.
- **C.** When it can't make meaningful progress, such as the same step failing twice, it should escalate with a summary of what it tried.
- **D.** Raise the safety limit from 50 to 100 turns, so the agent has enough room to work through the hardest cases before it has to stop.

**Q14.** For a roaming dispute covering January to March, the billing subagent returns January and February usage, and reports that March records are unavailable because the archive service is down. The triage agent currently tells the customer "your roaming usage looks normal". What should it do?

- **A.** Treat the whole analysis as failed and tell the customer that nothing can be checked until the archive service is fully working again.
- **B.** Answer as now, since two of the three months look normal, and the March records are likely to show the same pattern as the others.
- **C.** Answer for January and February, say plainly that March couldn't be checked and why, and follow up on March.
- **D.** Estimate March usage from the January and February figures, and present all three months to the customer as one complete analysis.

**Q15.** You plan to let the agent apply credits under $20 automatically and send larger ones to a human, using the agent's own confidence score (1–10) to send uncertain cases to review. In a test, credits the agent rated 9 or 10 were wrong 15% of the time. What should you do?

- **A.** Calibrate routing on a labelled sample of real cases instead of self-rated confidence, and keep sampling automated credits for review.
- **B.** Automate all credits under $20 regardless of confidence because small mistakes cost less than the human review would.
- **C.** Ask the agent to explain its reasoning step by step before it gives each score, which will make its confidence ratings accurate.
- **D.** Raise the threshold so that only the cases the agent rates as 10 out of 10 are automated, because higher self-ratings must be more reliable.

## Scenario B: developer productivity agent

You're building an internal developer-productivity agent with the Claude Agent SDK. It helps engineers explore an unfamiliar 15-year-old Java and Python codebase, explain legacy systems, generate boilerplate and automate repetitive changes. It uses the built-in tools (Read, Write, Edit, Bash, Grep, Glob) and connects to MCP servers for the issue tracker and the internal docs site.

**Q16.** An engineer asks the agent to "find every Kubernetes manifest in the repo". The manifests are YAML files named `*-deployment.yaml` or `*-service.yaml`, spread across dozens of folders. The agent is spending many turns running content searches for the word "kind:". Which built-in tool fits this request best?

- **A.** Bash running `ls -R` from the repository root, then searching that full listing in the conversation for the two filename patterns.
- **B.** Grep for `apiVersion:` across the whole repository, because each manifest contains that line near the top of the file.
- **C.** Read on each top-level folder in turn, so the agent can list its contents and spot the manifest files by looking through them.
- **D.** Glob, with patterns such as `**/*-deployment.yaml` and `**/*-service.yaml`, because the task is to find files by name.

**Q17.** The agent's Edit call to rename a parameter in `billing/Invoice.java` keeps failing. The text it targets, `amount = 0;`, appears four times in the file, and only one should change. What should the agent do?

- **A.** Make the Edit's target text unique by including surrounding lines; failing that, Read the file and Write it back corrected.
- **B.** Give up on the change and tell the engineer that Edit cannot modify files that contain repeated lines of code.
- **C.** Use Edit with `replace_all` set to true, so every occurrence of the text changes and the edit can no longer fail on uniqueness.
- **D.** Run a Bash `sed` command that replaces the first occurrence of `amount = 0;` in the file, as the first one is most likely the right one.

**Q18.** An engineer asks: "How does an order get from the REST API to the warehouse system?" The agent's first move is to Read every file under `src/` one by one, and it runs out of useful context long before it reaches the warehouse code. What exploration strategy should it use?

- **A.** Glob for each file whose name contains "order" or "warehouse" and Read all of them in full before trying to answer the engineer.
- **B.** Start from the entry point by Grepping for the order route's handler, then Read only the files the trail leads to, step by step.
- **C.** Read every file under `src/` as before, but in parallel batches, e.g. 20 files per turn, so the full contents arrive with less overall waiting.
- **D.** Ask the engineer to find the relevant files first and paste their contents into the conversation, so the agent reads only the right ones.

**Q19.** Every engineer on the team should get the issue-tracker MCP server automatically when they clone the repository, but each person must use their own API token, and tokens must never be committed. How should the server be configured?

- **A.** In each engineer's `~/.claude.json`, with their own token written in, and a wiki page that explains how to add it.
- **B.** In the project's `.mcp.json`, committed to the repository, with a shared service-account token written into the file so that it works for everyone straight away.
- **C.** In a `.mcp.json` that is listed in `.gitignore`, with each engineer copying the file from a colleague and replacing the token by hand.
- **D.** In the project's `.mcp.json`, committed to the repo, with the token written as `${TRACKER_TOKEN}` so each engineer's own environment variable is used.

**Q20.** One engineer wants to try an experimental MCP server for her own note-taking app while she works on this project. Nobody else on the team needs it, and it shouldn't appear in their sessions. Where should she configure it?

- **A.** At local or user scope in her own Claude Code configuration, so it never appears in the shared `.mcp.json` or in teammates' sessions.
- **B.** In the project's `CLAUDE.md`, with an instruction telling Claude to connect to the note-taking server only in her own sessions.
- **C.** In a new skill inside `.claude/skills/` that starts the note-taking server whenever she runs the skill herself from her own sessions.
- **D.** In the project's shared `.mcp.json`, with a comment asking her teammates to decline the approval prompt for that one server when they start Claude Code.

**Q21.** The internal docs MCP server has a `search_docs` tool that understands the docs' structure and returns ranked, deduplicated results. Logs show the agent rarely uses it: it prefers running built-in Grep over a local copy of the docs, and its answers miss the relevant pages. `search_docs`'s description is "Searches documentation". What should you change first?

- **A.** Remove Grep from the agent's available tools, so the agent has no other way to search and is forced to use `search_docs` every time.
- **B.** Add a system-prompt instruction saying "always prefer MCP tools over built-in tools", so the agent routes all of its searches to `search_docs`.
- **C.** Merge `search_docs` and Grep into one wrapper tool that runs both searches and returns the combined results to the agent.
- **D.** Expand `search_docs`'s description to say what it searches, what it returns, and when to use it rather than Grep, so that Claude can choose it.

**Q22.** To keep the main conversation small, the agent hands codebase exploration to an `explorer` subagent with the brief "Find out how authentication works." The explorer comes back with a general overview of the auth library, while the engineer needed to know which services skip the token check. What is the best fix?

- **A.** Run three explorer subagents with the same brief, and give the engineer whichever of the three overviews seems to be the most relevant.
- **B.** Put the actual goal and scope in the brief, naming the question to answer, the folders to cover and the form the answer should take.
- **C.** Give the explorer the full main conversation as its context (every message so far), so it can work out what the engineer was really asking about.
- **D.** Stop using a subagent for exploration and let the main agent explore the codebase itself.

**Q23.** An engineer asks the agent to "add tests to the legacy payments module", which has 140 files and almost no tests. The agent starts writing unit tests for the first file alphabetically and is still on small helper functions after an hour. How should it break the task down?

- **A.** Split the 140 files into ten groups of 14 and start ten subagents at once, each writing tests for its own group with no shared plan.
- **B.** Ask the engineer for a complete, ordered list of each function to test before writing anything, and follow that list exactly.
- **C.** Write one test file per source file in alphabetical order as now, so every file is covered by the end and none is accidentally skipped.
- **D.** First map the module's structure and find the high-risk, high-traffic paths, then write tests in that order, adjusting as it learns.

**Q24.** After a long analysis session, an engineer wants the agent to try two different refactoring approaches for the same module, starting from the same analysis, and compare them. Using the Agent SDK, she forks the session twice with `fork_session=True`, and both forks edit files in the same working directory. What problem should she expect?

- **A.** None: each fork gets its own private copy of the working directory along with the conversation, so the two approaches stay fully separate on disk.
- **B.** She must save the analysis to a file first, because a fork carries over only what is on disk, not the conversation itself.
- **C.** Forking branches the conversation but not the filesystem, so both forks' edits land in the same files and each approach sees the other's changes.
- **D.** Forking only works with `ClaudeSDKClient`, so she must rewrite her `query()` script before she can branch the session at all.

**Q25.** Engineers want the agent to be free to run Bash, but a recent incident showed it once ran `git push --force` to a shared branch. Security asks that force-pushes never happen through the agent, whatever the prompt says. Which control should you add?

- **A.** A weekly audit of the shared branches' history that finds any force-pushes and asks the responsible engineer to restore the lost commits.
- **B.** A sentence in the system prompt, repeated twice, saying that the agent must never force-push to any branch under any circumstances.
- **C.** A PostToolUse hook on Bash that detects a force-push in the command after it has run and then sends an alert to the security team.
- **D.** A PreToolUse hook on Bash that denies any command containing a force-push, so that the rule holds whatever the prompt says.

**Q26.** A teammate's prototype loop calls Claude, runs every requested tool, and then calls Claude again with only the tool results, leaving out Claude's previous message containing the `tool_use` blocks. The API rejects the request. What is the fix?

- **A.** Wrap the tool results in a plain-text user message instead, without any `tool_use_id` values, so that the API no longer tries to pair them.
- **B.** Send the tool results as a system prompt instead of as a message, so the conversation keeps alternating between user and assistant.
- **C.** Append Claude's full response as an assistant message, then send the tool results in a user message right after it.
- **D.** Start a new conversation for each round, containing only the original question and the latest tool results, to keep each request small.

**Q27.** An engineer says Claude Code isn't following the conventions in `services/legacy/CLAUDE.md` while she edits files in that folder. She isn't sure which instruction files are actually in effect in her session. What is the quickest way to check?

- **A.** Copy the folder's rules into the root `CLAUDE.md`, so that they are definitely loaded in every session.
- **B.** Run `/memory` in that session to see the instruction files in use, and check that the folder's file is there.
- **C.** Add a PostToolUse hook that returns `additionalContext` listing every CLAUDE.md file in the repository after each edit.
- **D.** Run `/init` in that folder, so that Claude Code regenerates its `CLAUDE.md` and reports which instructions it picked up.

**Q28.** An engineer must replace a deprecated XML library across 45 files in three services. Several call sites use the library in unusual ways, and she isn't sure the replacement API supports all of them. How should she use Claude Code?

- **A.** Ask for the change directly across all 45 files in one go, then rely on the compiler and the test suite to show which call sites broke.
- **B.** Ask for the change directly one file at a time, without a plan, accepting each edit as it comes and handling surprises as they appear.
- **C.** Start in plan mode to map the call sites, flag the unusual uses and agree an approach, then implement, possibly service by service.
- **D.** Stay in plan mode for the whole migration, including the implementation, so Claude never edits a file without first producing a new plan.

**Q29.** The productivity agent runs as a long-lived assistant that an engineer keeps open all day. After a few hours every request is slow and expensive, because the whole day's history, including hundreds of old tool results, is sent with each call. Which design keeps it responsive without losing what matters?

- **A.** Retain the full history, and switch to a model with a larger context window, so that nothing from the day ever has to be dropped from the context.
- **B.** Keep only recent turns in a sliding window, and carry decisions and key facts forward in a short notes block sent with each call.
- **C.** Clear the whole history every hour and start again with no carried-over context, so each call stays small no matter how long the day runs.
- **D.** Keep the full history, but ask the agent in its system prompt to focus only on the most recent turns and ignore older tool results.

**Q30.** A multi-agent job generates tests for 30 modules overnight. It crashed at module 19, and restarting it from scratch wastes hours, because the agents redo modules that were already finished. How should the job be designed so it can recover?

- **A.** Have each agent save its state to a file, and keep a manifest of finished modules that the coordinator reads on restart.
- **B.** Run the whole job inside a single very long session, so the conversation history itself shows which modules were already finished.
- **C.** Have each agent write its finished test files only at the very end of the job, so a crash leaves no half-done modules behind.
- **D.** Run all 30 modules as one parallel batch with more agents, so a crash costs less time and a restart finishes sooner.

## Scenario C: Claude Code in continuous integration

You're adding Claude Code to your company's CI pipeline (GitHub Actions). On every pull request it reviews the change and posts inline comments; nightly, it generates missing tests for recently changed code. Developers have said they will ignore the bot if its comments are noisy, so false positives matter as much as missed bugs.

**Q31.** The review job runs `claude -p ... --output-format json --max-turns 15`. Occasionally a run stops at the turn limit before finishing, but the posting script still reads the JSON and, finding no findings, marks the PR as "no issues found". What should the script do?

- **A.** Retry the review with the same settings until a run returns at least one finding, then post those findings to the PR.
- **B.** Remove `--max-turns`, so the review can always run to completion, however long a very large pull request takes.
- **C.** Post "no issues found" as now, but add a footnote to the PR comment saying the review may have been cut short.
- **D.** Check the result fields, such as `subtype` and `is_error`, and treat a run that didn't complete as "review incomplete", never as a clean pass.

**Q32.** The CI reviewer should read linked Jira tickets to check that a PR does what its ticket says. A teammate proposes writing a custom MCP server for Jira. A well-maintained community Jira MCP server already covers reading tickets and comments. What is the best choice?

- **A.** Write a custom Jira server anyway, because servers written by other people can never be configured safely in a shared project file.
- **B.** Paste each linked ticket's text into the review prompt with a shell script, so no MCP server is needed for this at all.
- **C.** Use the existing community Jira server, configured in `.mcp.json` with the token from an environment variable, and build custom servers only for team-specific workflows.
- **D.** Give the reviewer Bash with `curl` and the Jira API token, so that it can call the Jira REST API directly in each run.

**Q33.** When developers push new commits to a PR, the review re-runs on the whole change and posts the same comments again, including ones about issues that were already fixed. Developers are starting to ignore the bot. What is the best fix?

- **A.** Pass the previous run's findings into the new run, so that it reports only new issues or ones that are still not addressed.
- **B.** Run the review only once per PR, when it is first opened, and skip all later pushes to avoid repeating any of the comments.
- **C.** Delete all of the bot's earlier comments on the PR before each new run, so that only the latest set of review comments is ever visible.
- **D.** Review only the most recent commit on each re-run, never the whole PR, so the bot cannot see code it has already commented on.

**Q34.** The nightly test-generation job produces tests that ignore the team's fixtures and conventions, which every developer's local Claude Code sessions follow. The conventions are documented in a wiki page. How do you give the CI runs the same context?

- **A.** Fine-tune a model on the existing tests, so the generated tests pick up the team's fixtures and conventions automatically.
- **B.** Paste the full wiki page into the prompt string of the nightly job's command, and update it by hand whenever the wiki changes.
- **C.** Have each developer's `~/.claude/CLAUDE.md` copied to the CI runner before each job, so the runner gets the same instructions as people do.
- **D.** Put the testing standards and fixture conventions in the project `CLAUDE.md`, which is versioned with the code and which Claude Code also loads in the CI runs.

**Q35.** On a few very large PRs, the review job ran for over an hour and used much more API budget than expected. You want each review to be bounded in both time and cost. What should you add to the `claude -p` command?

- **A.** Split each large PR into chunks and review them in parallel sessions, so that no single review runs for very long.
- **B.** `--max-turns` and `--max-budget-usd` limits, and treat a run that hits them as needing human review rather than as a pass.
- **C.** A sentence in the prompt asking Claude to keep the review short and inexpensive, especially on PRs that change many files.
- **D.** A rule that skips the AI review entirely for any PR that changes more than 20 files, as those are too expensive to review.

**Q36.** The review step should only read code. A teammate set `--allowedTools "Read,Grep,Glob"` and believes the reviewer now cannot run any other tool. Which statement is accurate?

- **A.** `--allowedTools` blocks the listed tools; to make Read, Grep and Glob the only usable tools, they must be listed in `--tools` instead.
- **B.** `--allowedTools` pre-approves the listed tools; to limit which tools exist at all, use `--tools` or `--disallowedTools`.
- **C.** The teammate is right: `--allowedTools` is the complete list of tools Claude Code can use, and each tool not on it is removed from the session.
- **D.** `--allowedTools` only applies to interactive sessions; in `-p` mode every tool is always available, whatever flags are set.

**Q37.** A rule with `paths: ["src/**/*.py"]` holds conventions for HTTP handlers, which all live in `src/api/handlers/`. Developers editing data-science notebooks' helper modules in `src/analysis/` complain that Claude applies handler conventions to their code. What should change?

- **A.** Narrow the glob to the handler files, such as `src/api/handlers/**/*.py`, so the rule loads only where it applies.
- **B.** Move the analysis helpers out of `src/` into a top-level folder, so the existing broad glob no longer matches them.
- **C.** Delete the rule and move the handler conventions into the root `CLAUDE.md`, so they're visible in each session and Claude can judge where they fit.
- **D.** Add a sentence to the rule saying "ignore this rule for analysis code", and keep the broad `src/**/*.py` glob as it is now.

**Q38.** The nightly job generates tests for a new date-parsing function, but the tests only cover happy paths and the function still fails in production on unusual inputs. What workflow most improves the generated tests and the code together?

- **A.** Write edge-case tests first, such as empty input and time zones, then have Claude iterate on the code against the exact failures.
- **B.** Ask Claude to generate twice as many tests (40 instead of 20) for the function, on the basis that more tests will eventually include the edge cases.
- **C.** Add the instruction "write thorough tests" to the job's prompt, so that the generated tests cover more of the function's behaviour.
- **D.** Ask Claude to rate the quality of its own generated tests from 1 to 10, and regenerate them whenever it rates the tests below 7.

**Q39.** The CI reviewer keeps flagging the use of `float` for money in the `analytics/` folder, where it's acceptable, while the same pattern really is a bug in `billing/`. The money rule is written in the root `CLAUDE.md`. How do you scope it correctly?

- **A.** Move the money rule out of the root file into `billing/CLAUDE.md` or a path-scoped rule for `billing/**`, so it only applies there.
- **B.** Keep the rule in the root file and add "except in analytics" to it, then add the same kind of exception for each other folder that complains.
- **C.** Remove the money rule entirely, because a rule that produces false positives in one folder cannot be trusted in any of the other folders.
- **D.** Retain the rule in the root file, and have the CI script delete any comment about floats on files whose path starts with `analytics/`.

**Q40.** Developers want to run exactly the same review locally, before pushing, that CI runs on the PR, with the same checklist, from inside Claude Code. What should you create?

- **A.** A section in the root `CLAUDE.md` containing the checklist, so that Claude applies it automatically to each single request.
- **B.** A project slash command in `.claude/commands/` holding the checklist, committed to the repo so everyone has it.
- **C.** A copy of the CI workflow file in every developer's home folder, which they run by hand with a local GitHub Actions emulator.
- **D.** A personal command in each developer's `~/.claude/commands/`, which they copy from a wiki page whenever the checklist is updated.

**Q41.** The reviewer's comments fall into four categories. Developers accept most comments about security and bugs, but reject about 80% of comments about "maintainability" and "naming". They now distrust all of the bot's comments. What is the most effective first change?

- **A.** Keep all four, and label each comment with its category so developers can skip the ones they dislike.
- **B.** Retain all four categories, and add "only report issues you are highly confident about" to the end of the prompt for every category.
- **C.** Retain all four categories, but post the maintainability and naming comments as collapsed comments, so they take up less space on the PR.
- **D.** Pause the high false-positive categories, keep security and bugs, and improve those prompts before turning them on again.

**Q42.** Developers complain that severity labels are inconsistent: a missing null check is "critical" on one PR and "low" on another. The prompt says "rate each issue as critical, high, medium or low". What is the best fix?

- **A.** Define each severity level with a concrete code example of what belongs in it, so that every rating is anchored to examples.
- **B.** Reduce the scale to two levels, e.g. "important" and "minor", and let Claude decide for itself which of the two applies each time.
- **C.** Have a second Claude call re-rate every issue, and keep the higher of the two severity ratings whenever the two calls disagree.
- **D.** Ask Claude to explain its reasoning before giving each severity, without defining the levels any more precisely in the prompt.

**Q43.** Developers dismiss about 40% of the reviewer's comments, but you can't tell which prompt instructions produce the noise. Each finding currently has a file, line and message. What change best lets you find and fix the source of the noise?

- **A.** Run every review twice and post only the findings that appear in both runs because noisy findings are less likely to repeat between runs.
- **B.** Ask developers to write a sentence explaining every dismissal, then read all the explanations at the end of each month to look for themes.
- **C.** Add a `detected_pattern` field to each finding, then count dismissals per pattern to see which instructions to tighten.
- **D.** Raise the reviewer's reporting threshold for each category until dismissals drop below 10%, without looking at which comments get dismissed.

**Q44.** The reviewer posts every finding directly to the PR. About one comment in six is wrong. You want humans to check the doubtful findings before they're posted, without reviewing everything. Which design fits?

- **A.** Post only the findings the reviewer marks as "high" severity, as high-severity findings are less likely to be wrong.
- **B.** Have a person review each finding before posting: any automated confidence measure is too unreliable to route on.
- **C.** Have the reviewer state an overall confidence for the whole review, and hold back the entire review when it's low.
- **D.** Have a verification pass record a confidence for each finding, calibrate a threshold on labelled past findings, and route only low-confidence findings to a human.

**Q45.** To cut costs, a teammate proposes moving both the pre-merge PR review (which blocks merging until it finishes) and the nightly test generation to the Message Batches API. What is the best response?

- **A.** Use batches for the nightly test generation, which can wait, but keep the pre-merge review that blocks merging synchronous.
- **B.** Move only the pre-merge review to batches, because it runs more often, and keep the nightly job synchronous so it finishes on time.
- **C.** Retain both synchronous, because batch requests cannot include the tool definitions that either of the two jobs needs.
- **D.** Move both to batches because the 50% saving is worth an occasional delay, and developers can merge without waiting for the review.

## Scenario D: structured data extraction

You're building a pipeline that extracts structured data from insurance claim documents: claim forms, repair estimates, medical invoices and handwritten notes. Claude returns data through tool use with JSON schemas; the results feed a claims system that pays out automatically below a set amount, so mistakes cost real money.

**Q46.** Your schema has `claim_type` with `enum: ["vehicle", "property", "medical"]`. About 4% of documents are other types, such as pet insurance or travel delays, and Claude squeezes them into one of the three, often "property". What schema change handles this best?

- **A.** Keep the three values, and reject every document that doesn't fit one of them, returning it to the customer to resubmit.
- **B.** Retain the three values, and add a prompt instruction telling Claude to pick whichever of the three existing types is the closest match to the document.
- **C.** Remove the enum and make `claim_type` a free-text string, so Claude can write in any claim type it finds in the document.
- **D.** Add `"other"` to the enum with a separate `claim_type_detail` field, plus `"unclear"` for documents where the type genuinely can't be told.

**Q47.** A teammate says: "Now that we use strict tool use, the extracted data is guaranteed to be correct, so we can drop the validation step." Repair estimates sometimes list line items that don't add up to the stated total. Is the teammate right?

- **A.** Yes: strict mode makes Claude re-read the document until each value is correct, so validation would only repeat work already done.
- **B.** Yes: strict mode checks that every number is consistent with the others, so a total that doesn't match its line items would be rejected.
- **C.** No, because strict mode guarantees the output matches the schema's structure and types, not that the values are right, so semantic checks are still needed.
- **D.** No: strict mode only removes JSON syntax errors, so missing required fields and wrong types can still occur and need validation.

**Q48.** Over a month, validation failures cluster: 70% come from one insurer's repair estimates, where the total appears in a footer box that Claude often misreads. Currently each failure is just retried. What is the most useful improvement to the feedback loop?

- **A.** Record which source and layout each failure comes from, so that you can add prompt examples for the problem footer layout.
- **B.** Add a separate extraction schema for that insurer, with the footer total as its own required field.
- **C.** Lower the validation threshold for that insurer, so totals within 10% of the sum of the line items are accepted as correct.
- **D.** Raise the retry limit for each document (from three attempts to ten), so that more of the failing estimates eventually pass validation.

**Q49.** Dates arrive as "03/04/2026", "4 March 26", "2026-03-04" and "March 4th". Downstream needs ISO 8601. Validation often fails on dates, and retries help only sometimes. What is the best change?

- **A.** Extract each date twice in separate calls and keep it only when both agree, sending any mismatch to human review.
- **B.** Retry every failed date up to ten times with the message "invalid date, try again", and keep the first attempt that passes.
- **C.** Accept dates in any format from Claude, and convert them afterwards with a date-parsing library, e.g. `dateutil`, without checking the results.
- **D.** State the output format, dates as YYYY-MM-DD, in the prompt with examples covering the ambiguous formats, and keep validating.

**Q50.** Claims arrive continuously, and each must be extracted within 30 hours of arrival. You want the 50% batch discount; the Message Batches API can take up to 24 hours to finish a batch. How often should you submit batches?

- **A.** Once a week, to make each batch as large as possible, which maximises the discount and reduces how many batches you manage.
- **B.** Every 12 hours, which halves how many batches you manage, because each batch still finishes within the 24-hour window.
- **C.** Every 4 hours, so that the wait before submission plus up to 24 hours of processing stays within 30 hours with some margin.
- **D.** Once a day, at midnight, since each batch finishes within 24 hours and the SLA allows 30 hours in total for each claim.

**Q51.** Before re-running extraction on 80,000 archived claims through the Message Batches API, the team plans to submit them all with a prompt they've just written. Past large runs needed several costly re-submissions because of prompt problems. What should they do first?

- **A.** Submit the 80,000 through the synchronous API instead, so that problems with the prompt show up sooner in the results.
- **B.** Refine the prompt on a representative sample of documents, measuring first-pass success, before submitting the full volume.
- **C.** Submit all 80,000 at once, then fix the prompt based on the failures and resubmit everything, which is cheaper at batch prices.
- **D.** Split the 80,000 into 80 batches of 1,000 and submit them all together, so one bad batch doesn't affect the others.

**Q52.** Medical invoices come in very different layouts: some list treatments in a table, some in paragraphs, some across several pages with a summary at the end. Extraction quality varies a lot by layout. The instructions describe the fields in prose. What is the most effective improvement?

- **A.** Use a separate extraction tool for each of the three layouts, and let Claude pick the tool for each document.
- **B.** Convert each document to a single standard layout with a rule-based script before extraction, and send only that version.
- **C.** Add a detailed paragraph for each layout describing in words where the treatments and totals usually appear in it.
- **D.** Add a few examples showing correct extraction from different layouts, including one where the summary contradicts a page.

**Q53.** Some claims include a 200-page medical file. A single extraction call over the whole file misses treatments described in the middle and confuses dates between visits. How should you break down the work?

- **A.** Extract only from the first and last 20 pages, since summaries are usually at the start and end of a medical file.
- **B.** Extract per section or visit in focused passes, then run a separate pass that combines them and checks dates and totals.
- **C.** Send the whole file twice in two separate calls and keep the extraction that has more treatments listed in it.
- **D.** Send the whole file in one call with a higher `max_tokens` (enough to list every treatment), so nothing from the 200 pages is left out.

**Q54.** You move to a coordinator with specialist extraction subagents, one per document type. Each subagent extracts well, but the coordinator never checks that every document in a claim was processed, and some claims are paid with a document missing. What should the coordinator do?

- **A.** Send each document to every subagent, so each document is processed several times and none can be missed.
- **B.** Track every document in the claim against the subagents' results, and re-dispatch or flag any document that has no result before the claim continues.
- **C.** Ask each subagent at the end of its task whether it thinks any documents were missed, and continue if they all say no.
- **D.** Have each subagent write its results to a shared file, so that the coordinator can read whatever ends up there at the end.

**Q55.** Claims with low-confidence fields go to a human adjuster. Adjusters receive only the claim ID and "needs review", so they re-read every document from scratch, and reviews take 40 minutes on average. What should the hand-off contain?

- **A.** A free-text paragraph written by Claude summarising the claim in friendly language for the adjuster to read first.
- **B.** The full extraction log and the complete conversation history for the claim, so that the adjuster has every piece of information that is available.
- **C.** The fields needing review, each with its value, source excerpt, page and reason for flagging, since the adjuster can't see the extraction run.
- **D.** Claude's overall confidence score for the whole claim, so the adjuster knows how carefully to review it before approving.

**Q56.** Your extraction runs on Claude Haiku 5.5, which accepts forced `tool_choice`. The request includes `extract_claim_form` and two lookup tools. Each claim has one claim form, and `extract_claim_form` must be called on it every time, never a text reply. Which `tool_choice` setting fits?

- **A.** `{"type": "none"}`, combined with a prompt asking Claude to write the claim form's fields as JSON in its reply.
- **B.** `{"type": "auto"}`, which lets Claude decide whether a tool is needed, since it will usually choose the extraction tool.
- **C.** `{"type": "tool", "name": "extract_claim_form"}`, which forces Claude to call that exact tool.
- **D.** `{"type": "any"}`, which guarantees a tool call, so Claude will choose `extract_claim_form` among the tools.

**Q57.** The extraction agent calls `lookup_policy` to check that a claim's policy number exists. When a policy number is badly formatted, the tool returns "Error", and the agent retries the same input five times. What should the tool return instead?

- **A.** A validation error, not retryable as sent, saying policy numbers must be 10 digits long.
- **B.** A successful result with `policy: null`, so the agent treats the claim as uninsured.
- **C.** The same "Error" message as now, but returned only once, after which the tool refuses to accept any further calls.
- **D.** A transient error marked retryable, so the agent waits and tries the same policy number again a little later.

**Q58.** Fields extracted with high confidence are now accepted automatically. Six months later, nobody knows whether accuracy on those auto-accepted fields has drifted, because no one looks at them any more. What should you add?

- **A.** Review of only the fields with the lowest confidence scores, since those are the ones most likely to contain errors.
- **B.** Ongoing stratified random sampling of auto-accepted fields by document type, checked by humans.
- **C.** Lower the threshold a little each quarter, so that more fields get human review as time goes on.
- **D.** A monthly prompt asking Claude to estimate how accurate its high-confidence extractions have been over the past month.

**Q59.** An auditor asks why a $3,400 payout used a treatment date of 12 March, when another page of the same claim says 21 March. Your extraction output has only the final values, with no link back to the documents. What should the extraction record from now on?

- **A.** For each field, the source document, page and a short excerpt, and a flag when sources disagree, keeping both values.
- **B.** Only the most recent date when sources disagree, as later pages of a claim usually contain the corrected information.
- **C.** Only the final value as now, plus a log of the total number of pages that were processed for each claim in the system.
- **D.** The full text of each document attached to each extracted record, so that the auditor can search it again if needed.

**Q60.** For each claim the agent calls `lookup_policy`, then `get_repair_rates`, then `extract_claim_form`, in a loop. A developer suggests ending the loop as soon as `extract_claim_form` has been called, since that's always the last step. What is the problem with this?

- **A.** None, provided `extract_claim_form` is always listed last in the tools array, so that Claude calls it last.
- **B.** The loop should instead end as soon as Claude's reply contains any text, since text means the agent has finished thinking.
- **C.** The agent may need more turns after it, such as to handle a tool error or a follow-up lookup, so the loop should end when `stop_reason` is `end_turn`.
- **D.** None, as long as the system prompt also tells Claude to call `extract_claim_form` only once everything else is finished.

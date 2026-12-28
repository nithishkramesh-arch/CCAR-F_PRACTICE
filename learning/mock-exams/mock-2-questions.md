# Mock exam 2

**Fri Feb 5 · 60 questions · 120 minutes · one correct answer per question.** Don't open before Fri Feb 5.

Write your answers in `notes/mock-2-answers.md`, then check them against [the answer key](mock-2-answers.md).

---

## Scenario A: customer support resolution agent

You're building a support agent with the Claude Agent SDK for a mobile phone network. It handles bill disputes, plan changes, roaming charges and account problems through custom MCP tools on a server registered as `support`: `get_customer`, `get_bill`, `apply_credit`, `change_plan` and `escalate_to_human`. The target is 80%+ first-contact resolution, while escalating the cases that truly need a person.

**Q1.** A customer writes: "I was charged roaming in France although I have the EU add-on, my new plan hasn't started, and your app logs me out every day." The agent credits the roaming charge, says "Glad I could help!" and ends. Two of the three problems were never looked at. What should change?

- **A.** Have the agent answer only the first issue in each reply, and ask the customer to send the remaining issues one at a time afterwards.
- **B.** Have the agent escalate every message that contains more than one issue, since those cases are too complex for it to handle reliably.
- **C.** Raise `max_tokens`, so that the agent's reply has enough room to mention all three of the issues.
- **D.** Have the agent list each separate issue, investigate all of them (in parallel where possible), and reply once covering every one.

**Q2.** The agent verifies the customer with `get_customer`, but logs show it occasionally applies a credit to a bill that belongs to a different account, when a customer mistypes their bill number. Credits can't easily be reversed. What is the most reliable safeguard?

- **A.** In code, refuse `apply_credit` unless the bill's account ID matches the verified customer, and return an error explaining the mismatch.
- **B.** Add few-shot examples to the system prompt showing the agent checking that each bill belongs to the verified customer before crediting it.
- **C.** Ask the customer to type their bill number twice, and only continue when the two numbers they typed match each other exactly.
- **D.** Instruct the agent in the system prompt to read the bill's account name back to the customer before applying any credit to it.

**Q3.** You're deciding which of four rules to enforce with hooks and which to leave to the system prompt: (1) a friendly tone; (2) no credit above $100 without a manager; (3) offer the loyalty discount to customers who mention leaving; (4) never change a plan for an unverified customer. Which rules need hooks?

- **A.** Rules 1 and 3, because they are the ones the agent forgets most often, while rules 2 and 4 are clear enough to follow from the prompt.
- **B.** Only rule 2, because hooks are only for limits on amounts, while identity checks like rule 4 must be handled by the system prompt.
- **C.** Rules 2 and 4, because they must hold every time and code can check them; rules 1 and 3 are judgement calls best left to the prompt.
- **D.** All four rules, because hooks are always more reliable than prompts, so every rule the business cares about should be enforced in code.

**Q4.** `get_customer` returns the customer's full card number and date of birth along with their account details. The agent doesn't need either to do its job, and compliance says they must never appear in the agent's context or logs of its reasoning. What is the best way to achieve this?

- **A.** A PreToolUse hook on `mcp__support__get_customer` that denies the call whenever the customer's account has a card on file.
- **B.** A PostToolUse hook on `mcp__support__get_customer` that removes those fields and returns the cleaned result as `updatedToolOutput`.
- **C.** A system-prompt instruction telling the agent never to repeat a card number or date of birth in any of its replies to the customer.
- **D.** A PostToolUse hook that adds `additionalContext` warning the agent that the result contains sensitive fields it must not use.

**Q5.** In about 2% of conversations the agent's reply ends mid-sentence, and your loop treats it as the final answer. Logs show `stop_reason` is `max_tokens` on these responses. How should the loop handle this?

- **A.** Treat `max_tokens` the same way as `end_turn`, since the reply is mostly complete, and add "..." at the end of the cut-off text.
- **B.** Ask Claude in the system prompt to keep every reply under 100 words, so that no response is ever long enough to be cut off.
- **C.** Treat `max_tokens` as an incomplete response: raise the limit or continue the response, and never show it to the customer as final.
- **D.** Treat `max_tokens` as a tool request, and run any tools that are mentioned in the partial text before calling Claude again.

**Q6.** For complex bill disputes, the agent hands a 12-month usage analysis to an `analyst` subagent with the brief "Analyse this customer's usage." The analyst returns a generic usage summary that never mentions the disputed roaming charges. What should the brief include?

- **A.** A request for a longer, more detailed analysis, so that the summary is more likely to include the roaming charges this time.
- **B.** The verified customer ID, the disputed charges and dates, and the question to answer: whether the usage supports each charge.
- **C.** The full transcript of the customer conversation so far, with an instruction to work out from it what kind of analysis is needed.
- **D.** Nothing more, but the analyst should be given every tool the main agent has, so it can find the dispute details for itself.

**Q7.** A customer's dispute was paused yesterday while the agent waited for the billing team to confirm a charge. You stored the session ID. Nothing in the account has changed since, and the customer replies today with "any news?". What is the best approach?

- **A.** Start a new session, and paste the full transcript of yesterday's session into the first user message to restore its context.
- **B.** Resume the stored session, so the agent continues with the full context of the dispute, and check for the billing team's reply.
- **C.** Start a new session with no context, and ask the customer to explain the dispute again from the start so that the details are fresh.
- **D.** Fork the stored session with `fork_session=True`, since a session can only be resumed on the same day it was created.

**Q8.** The agent often uses `apply_credit` when a customer asks to move to a cheaper plan, instead of `change_plan`. `apply_credit`'s description is "Adjusts the customer's charges" and `change_plan`'s is "Updates the customer's plan". What is the most effective first step?

- **A.** Add a rule to the system prompt that says the agent must never use `apply_credit` when the customer mentions the word "plan" in their message.
- **B.** Merge the two tools into one `update_account` tool that takes an `action` argument and works out internally which change to make.
- **C.** Rewrite both descriptions: what each does, an example request, and when not to use it (e.g. "for plan changes use `change_plan`").
- **D.** Add eight few-shot examples to the system prompt showing plan-change requests routed to `change_plan`.

**Q9.** Support agents may not view the payment details of business accounts. When the agent calls `get_bill` for a business account, the tool currently returns "Error: request failed", and the agent retries several times before giving up. What should the tool return?

- **A.** An empty successful result, so that the agent concludes the business account simply has no bills on it and moves on.
- **B.** The same generic error as now, with a longer message apologising for the inconvenience to the customer.
- **C.** An error result with a transient category and `isRetryable: true`, so the agent tries again later in case access is granted by then.
- **D.** An error result with a permission category and `isRetryable: false`, explaining that business payment details need the billing team.

**Q10.** You're splitting the system into a triage agent that talks to customers and a billing subagent that investigates charges. Currently both have all five tools. The billing subagent has twice changed a plan while investigating a bill. How should tools be assigned?

- **A.** Keep all five tools on both agents, and set the billing subagent's `tool_choice` to force `get_bill` on every turn.
- **B.** Give the billing subagent only what investigation needs, e.g. `get_bill`, and keep `change_plan` and `apply_credit` with the triage agent.
- **C.** Keep all five tools on both agents, and add a sentence to the billing subagent's prompt telling it not to change plans.
- **D.** Remove `change_plan` from both agents, so that every plan change in the system is handled by a human from now on.

**Q11.** Your prompt for each turn is built as: system prompt, then a long block of account history, then the key facts of the case (amounts, dates, bill IDs), then the conversation. In long cases the agent misses key facts more often. What change is most likely to help?

- **A.** Remove the case facts block, since the same facts appear somewhere in the account history and conversation anyway.
- **B.** Keep the order, but put the case facts in capital letters so that they stand out from the account history.
- **C.** Repeat the full account history twice, before and after the case facts, so the agent sees the history in both positions.
- **D.** Put the key case facts at the start of the input, and trim the account history to what this case needs.

**Q12.** A customer writes angrily: "This is the third time I've been overcharged for roaming. Sort it out." The charge is a standard error with a documented fix that the agent can apply itself. The agent currently escalates any message with strong negative sentiment. What should it do?

- **A.** Acknowledge the frustration and fix it: apply the documented correction, explain what was done, and escalate only if the customer still wants a person.
- **B.** Apply the fix without acknowledging the frustration, since tone doesn't change what the correct action is.
- **C.** Escalate straight away, since an angry customer always needs a human and the agent risks making the situation worse.
- **D.** Ask the customer to calm down and rephrase the request politely before the agent takes any further action.

**Q13.** On some cases the agent loops: it re-checks the same bill, re-applies the same diagnosis and asks the customer the same question three or four times, without making progress. What should its instructions say about this?

- **A.** Ask the customer to describe the problem again from the beginning, in case they explained it badly the first time.
- **B.** Close the case with a polite message saying the issue could not be solved, and suggest that the customer contacts support again later.
- **C.** When it can't make meaningful progress, e.g. the same step has failed twice, it should escalate with a summary of what it tried.
- **D.** Keep trying until the customer gives up or the conversation reaches the 50-turn safety limit, so every possible avenue is explored.

**Q14.** The triage agent delegates usage analysis to a subagent. When the usage database times out, the subagent currently returns `{"findings": []}` as a normal result, and the triage agent tells the customer their usage looks normal. How should the subagent report this?

- **A.** As an empty result, as now, because the triage agent should never need to know about problems in the subagent's backend systems.
- **B.** As an exception that ends the whole conversation, so that the customer is told the system is down and asked to try again later.
- **C.** As a failure it couldn't recover from: what failed, what it tried, any partial results, and suggested next steps, so the coordinator can decide.
- **D.** As a result containing estimated usage based on the customer's previous months, so that the triage agent always has something to work with.

**Q15.** You plan to let the agent apply credits under $20 automatically and send larger ones to a human, using the agent's own confidence score (1–10) to send uncertain cases to review. In a test, credits the agent rated 9 or 10 were wrong 15% of the time. What should you do?

- **A.** Don't rely on self-rated confidence: calibrate routing on a labelled sample of real cases, and keep sampling automated credits for review.
- **B.** Automate all credits under $20 regardless of confidence, since small mistakes cost less than the human review would.
- **C.** Ask the agent to explain its reasoning before it gives each score, which will make its confidence ratings accurate.
- **D.** Raise the threshold so that only cases the agent rates as 10 are automated, since higher self-ratings must be more reliable.

## Scenario B: developer productivity agent

You're building an internal developer-productivity agent with the Claude Agent SDK. It helps engineers explore an unfamiliar 15-year-old Java and Python codebase, explain legacy systems, generate boilerplate and automate repetitive changes. It uses the built-in tools (Read, Write, Edit, Bash, Grep, Glob) and connects to MCP servers for the issue tracker and the internal docs site.

**Q16.** An engineer asks the agent to "find every Kubernetes manifest in the repo". The manifests are YAML files named `*-deployment.yaml` or `*-service.yaml`, spread across dozens of folders. The agent is spending many turns running content searches for the word "kind:". Which built-in tool fits this request best?

- **A.** Bash running `ls -R` from the repository root, then searching that full listing in the conversation for the two filename patterns.
- **B.** Grep for `apiVersion:` across the whole repository, because every manifest contains that line near the top of the file.
- **C.** Read on each top-level folder in turn, so the agent can list its contents and spot the manifest files by looking through them.
- **D.** Glob, with patterns such as `**/*-deployment.yaml` and `**/*-service.yaml`, because the task is to find files by name.

**Q17.** The agent's Edit call to rename a parameter in `billing/Invoice.java` keeps failing. The text it targets, `amount = 0;`, appears four times in the file, and only one should change. What should the agent do?

- **A.** Make the Edit's target text unique by including surrounding lines; failing that, Read the file and Write it back corrected.
- **B.** Give up on the change and tell the engineer that Edit cannot modify files that contain repeated lines of code.
- **C.** Use Edit with `replace_all` set to true, so that every occurrence of the text changes and the edit can no longer fail on uniqueness.
- **D.** Run a Bash `sed` command that replaces the first occurrence of `amount = 0;` in the file, since the first one is most likely the right one.

**Q18.** An engineer asks: "How does an order get from the REST API to the warehouse system?" The agent's first move is to Read every file under `src/` one by one, and it runs out of useful context long before it reaches the warehouse code. What exploration strategy should it use?

- **A.** Glob for every file whose name contains "order" or "warehouse" and Read all of them in full before trying to answer the engineer.
- **B.** Start from the entry point, e.g. Grep for the order route's handler, then Read only the files that the trail actually leads to, one step at a time as it goes.
- **C.** Read every file under `src/` as before, but in a parallel batch, so that the full contents arrive in fewer turns and with less overall waiting.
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

- **A.** Remove Grep from the agent's available tools, so that the agent has no other way to search and is forced to use `search_docs` every time.
- **B.** Add a system-prompt instruction saying "always prefer MCP tools over built-in tools", so the agent routes all of its searches to `search_docs`.
- **C.** Delete the local copy of the documentation, so that Grep finds nothing there and the agent eventually turns to `search_docs` instead.
- **D.** Expand `search_docs`'s description: what it searches, what it returns, and when to use it rather than Grep.

**Q22.** To keep the main conversation small, the agent hands codebase exploration to an `explorer` subagent with the brief "Find out how authentication works." The explorer comes back with a general overview of the auth library, while the engineer needed to know which services skip the token check. What is the best fix?

- **A.** Run three explorer subagents with the same brief, and give the engineer whichever of the three overviews seems to be the most relevant.
- **B.** Put the actual goal and scope in the brief: which question to answer, which folders to cover, and what form the answer should take.
- **C.** Give the explorer the full main conversation as its context, so it can work out for itself what the engineer was really asking about.
- **D.** Stop using a subagent for exploration and let the main agent explore the codebase itself.

**Q23.** An engineer asks the agent to "add tests to the legacy payments module", which has 140 files and almost no tests. The agent starts writing unit tests for the first file alphabetically and is still on small helper functions after an hour. How should it break the task down?

- **A.** Split the 140 files into ten groups of 14 and start ten subagents at once, each writing tests for its group with no shared plan.
- **B.** Ask the engineer for a complete, ordered list of every function to test before writing anything, and follow that list exactly.
- **C.** Write one test file per source file in alphabetical order as now, so that every file is covered by the end and none is accidentally skipped.
- **D.** First map the module's structure and find the high-risk, high-traffic paths, then write tests in that order, adjusting as it learns.

**Q24.** After a long analysis session, an engineer wants the agent to try two different refactoring approaches for the same module, starting from the same analysis, and compare them. Using the Agent SDK, she forks the session twice with `fork_session=True`, and both forks edit files in the same working directory. What problem should she expect?

- **A.** None: each fork gets a private copy of the working directory along with the conversation, so the two approaches stay fully separate on disk.
- **B.** Forking is not allowed after a long session; she must start two brand-new sessions and repeat the whole analysis in each of them.
- **C.** Forking branches the conversation, not the filesystem: both forks' edits land in the same files, so each approach sees the other's changes.
- **D.** The second fork overwrites the first fork's conversation history, so she can only compare the two approaches in the order they ran.

**Q25.** Engineers want the agent to be free to run Bash, but a recent incident showed it once ran `git push --force` to a shared branch. Security asks that force-pushes never happen through the agent, whatever the prompt says. Which control should you add?

- **A.** A weekly audit of the shared branches' history that finds any force-pushes and asks the responsible engineer to restore the lost commits.
- **B.** A sentence in the system prompt, repeated twice, saying that the agent must never force-push to any branch under any circumstances.
- **C.** A PostToolUse hook on Bash that detects a force-push in the command after it has run and then sends an alert to the security team.
- **D.** A PreToolUse hook on Bash that denies any command containing a force-push, with a reason explaining the alternative.

**Q26.** A teammate's prototype loop calls Claude, runs every requested tool, and then calls Claude again with only the tool results, leaving out Claude's previous message containing the `tool_use` blocks. The API rejects the request. What is the fix?

- **A.** Wrap the tool results in a plain-text user message instead, without any `tool_use_id` values, so that the API no longer tries to pair them.
- **B.** Send the tool results as a system prompt instead of as a message, so the conversation keeps alternating between user and assistant.
- **C.** Append Claude's full response as an assistant message, then the tool results in a user message after it.
- **D.** Start a new conversation for each round, containing only the original question and the latest tool results, to keep every request small.

**Q27.** An engineer says Claude Code isn't following the conventions in `services/legacy/CLAUDE.md` while she edits files in that folder. She isn't sure which instruction files are actually in effect in her session. What is the quickest way to check?

- **A.** Copy the folder's rules into the root `CLAUDE.md`, so that they are definitely loaded in every session.
- **B.** Run `/memory` in that session to see the instruction files in use, and check that the folder's file is there.
- **C.** Delete her `~/.claude/CLAUDE.md` and restart, on the assumption that her personal file is overriding the folder's rules for that service.
- **D.** Ask Claude to summarise from memory which rules it was given at the start of the session, and trust its answer as accurate.

**Q28.** An engineer must replace a deprecated XML library across 45 files in three services. Several call sites use the library in unusual ways, and she isn't sure the replacement API supports all of them. How should she use Claude Code?

- **A.** Ask for the change directly across all 45 files in one go, then rely on the compiler and the test suite to show which call sites broke.
- **B.** Ask for the change directly one file at a time, without a plan, accepting each edit as it comes and handling surprises as they appear.
- **C.** Start in plan mode to map the call sites, flag the unusual uses and agree an approach, then implement, possibly service by service.
- **D.** Stay in plan mode for the whole migration, including the implementation, so Claude never edits a file without first producing a new plan.

**Q29.** A two-hour exploration of the legacy billing system has filled the agent's context. It now refers to "the usual pattern" instead of naming the classes it found earlier, and it contradicts its own earlier findings. What is the best way to continue?

- **A.** Keep going in the same session, asking the agent to be more specific and to name the actual classes in each of its future answers.
- **B.** Have the agent save its key findings (classes, flows and open questions) to a scratchpad file, then compact or start fresh from that file.
- **C.** Start a fresh session with no notes and ask the agent to repeat the exploration more quickly, since it now knows roughly where to look.
- **D.** Switch to a model with a larger context window and replay the full two-hour transcript into it, so that every earlier detail is kept.

**Q30.** A multi-agent job generates tests for 30 modules overnight. It crashed at module 19, and restarting it from scratch wastes hours, because the agents redo modules that were already finished. How should the job be designed so it can recover?

- **A.** Have each agent save its state to a file, and keep a manifest of finished modules that the coordinator reads on restart.
- **B.** Run the whole job inside a single very long session, so the conversation history itself shows which modules were already finished.
- **C.** Have each agent write its finished test files only at the very end of the job, so a crash leaves no half-done modules behind.
- **D.** Add a retry loop around the whole job that restarts it from module 1 automatically after any crash.

## Scenario C: Claude Code in continuous integration

You're adding Claude Code to your company's CI pipeline (GitHub Actions). On every pull request it reviews the change and posts inline comments; nightly, it generates missing tests for recently changed code. Developers have said they will ignore the bot if its comments are noisy, so false positives matter as much as missed bugs.

**Q31.** A new CI step runs `claude "Review the changes in this pull request"`. The job never finishes and is killed by the runner after 60 minutes, although the same command works when a developer runs it in a terminal. What is the cause and fix?

- **A.** The review prompt is too long for CI; shorten it so that Claude Code can finish the whole review within the job's time limit.
- **B.** The runner has no internet access by default; allow outbound traffic to the API in the workflow file and rerun the job.
- **C.** GitHub Actions doesn't support Claude Code natively; run the command inside a Docker container that has a terminal attached to it.
- **D.** Without `-p` (print mode) Claude Code starts an interactive session and waits for input; run it as `claude -p "..."` in CI.

**Q32.** A script turns Claude's review into inline PR comments, but it breaks whenever the wording of the review changes. You need each finding as a file, line, severity and message that a script can read reliably. What should you change?

- **A.** Ask in the prompt for "one finding per line, in the format file:line:severity:message", and split each line on the colons in the script.
- **B.** Keep the free-text review and have a second Claude call rewrite it as a bulleted list, which the script then parses with a regular expression.
- **C.** Run with `--output-format json` and a `--json-schema` for a findings array, and read the validated structured output.
- **D.** Post the whole review as a single PR comment instead, so the script has nothing left to parse.

**Q33.** When developers push new commits to a PR, the review re-runs on the whole change and posts the same comments again, including ones about issues that were already fixed. Developers are starting to ignore the bot. What is the best fix?

- **A.** Pass the previous run's findings into the new run, and ask it to report only new issues or ones still not addressed.
- **B.** Run the review only once per PR, when it is first opened, and skip all later pushes to avoid repeating any of the comments.
- **C.** Delete all of the bot's earlier comments on the PR before each new run, so that only the latest set of review comments is ever visible.
- **D.** Review only the most recent commit on each re-run, never the whole PR, so that the bot cannot see code it has already commented on.

**Q34.** The nightly test-generation job produces tests that ignore the team's fixtures and conventions, which every developer's local Claude Code sessions follow. The conventions are documented in a wiki page. How do you give the CI runs the same context?

- **A.** Fine-tune a model on the existing tests, so that the generated tests pick up the team's fixtures and conventions automatically.
- **B.** Paste the full wiki page into the prompt string of the nightly job's command, and update it by hand whenever the wiki changes.
- **C.** Have each developer's `~/.claude/CLAUDE.md` copied to the CI runner before each job, so the runner gets the same instructions as people do.
- **D.** Put the testing standards and fixture conventions in the project `CLAUDE.md`, which is versioned with the code and which Claude Code also loads in the CI runs.

**Q35.** On a few very large PRs, the review job ran for over an hour and used much more API budget than expected. You want each review to be bounded in both time and cost. What should you add to the `claude -p` command?

- **A.** A shell `timeout` of five minutes around the command, and treat any run that is killed by the timeout as a passing review.
- **B.** `--max-turns` and `--max-budget-usd` limits, and treat a run that hits them as needing human review rather than as a pass.
- **C.** A sentence in the prompt asking Claude to keep the review short and inexpensive, especially on PRs that change many files.
- **D.** A rule that skips the AI review entirely for any PR that changes more than 20 files, since those are too expensive to review.

**Q36.** The review step should only read code. A teammate set `--allowedTools "Read,Grep,Glob"` and believes the reviewer now cannot run any other tool. Which statement is accurate?

- **A.** `--allowedTools` blocks the listed tools; to make Read, Grep and Glob the only usable tools, they must be listed in `--tools` instead.
- **B.** `--allowedTools` pre-approves the listed tools; to limit which tools exist at all, use `--tools` or `--disallowedTools`.
- **C.** The teammate is right: `--allowedTools` is the complete list of tools Claude Code can use, and every tool not on it is removed from the session.
- **D.** `--allowedTools` only applies to interactive sessions; in `-p` mode every tool is always available, whatever flags are set.

**Q37.** Your test conventions (pytest style, shared fixtures, naming) should apply whenever Claude writes or edits any test file, in CI and locally. Test files live next to source files across 40 folders. Where should the conventions go?

- **A.** In a rule file under `.claude/rules/` with a `paths` glob that matches all of the test files, such as `**/test_*.py`, wherever they live.
- **B.** In the nightly job's prompt only, since CI is where most of the tests are generated and local sessions can follow the wiki page.
- **C.** In each of the 40 folders' own `CLAUDE.md` files, so the conventions sit next to the tests they apply to in every folder of the repository.
- **D.** In the root `CLAUDE.md`, so they load in every session, including sessions that never touch a test file at all.

**Q38.** The nightly job generates tests for a new date-parsing function, but the tests only cover happy paths and the function still fails in production on unusual inputs. What workflow most improves the generated tests and the code together?

- **A.** Write tests for the edge cases first (empty input, time zones, invalid dates), then have Claude iterate on the code until they pass, feeding back exact failures.
- **B.** Ask Claude to generate twice as many tests as before for the function, on the basis that more tests will eventually include the edge cases.
- **C.** Add the instruction "write thorough tests" to the job's prompt, so that the generated tests cover more of the function's behaviour.
- **D.** Ask Claude to rate the quality of its own generated tests from 1 to 10, and regenerate them whenever it rates the tests below 7.

**Q39.** The CI reviewer keeps flagging the use of `float` for money in the `analytics/` folder, where it's acceptable, while the same pattern really is a bug in `billing/`. The money rule is written in the root `CLAUDE.md`. How do you scope it correctly?

- **A.** Move the money rule out of the root file into `billing/CLAUDE.md` or a path-scoped rule for `billing/**`, so it only applies there.
- **B.** Keep the rule in the root file and add "except in analytics" to it, then add the same kind of exception for every other folder that complains.
- **C.** Remove the money rule entirely, because a rule that produces false positives in one folder cannot be trusted in any of the other folders.
- **D.** Keep the rule in the root file, and have the CI script delete any comment about floats on files whose path starts with `analytics/`.

**Q40.** Developers want to run exactly the same review locally, before pushing, that CI runs on the PR, with the same checklist, from inside Claude Code. What should you create?

- **A.** A section in the root `CLAUDE.md` containing the checklist, so that Claude applies it automatically to every single request.
- **B.** A project slash command in `.claude/commands/` that contains the review checklist, committed so that every developer has the same one.
- **C.** A copy of the CI workflow file in every developer's home folder, which they run by hand with a local GitHub Actions emulator.
- **D.** A personal command in each developer's `~/.claude/commands/`, which they copy from a wiki page whenever the checklist is updated.

**Q41.** The reviewer's comments fall into four categories. Developers accept most comments about security and bugs, but reject about 80% of comments about "maintainability" and "naming". They now distrust all of the bot's comments. What is the most effective first change?

- **A.** Keep all four, and label each comment with its category so developers can skip the ones they dislike.
- **B.** Keep all four categories, and add "only report issues you are highly confident about" to the end of the prompt for every category.
- **C.** Keep all four categories, but post the maintainability and naming comments as collapsed comments, so they take up less space on the PR.
- **D.** Pause the high false-positive categories, keep security and bugs, and improve those prompts before turning them on again.

**Q42.** Developers complain that severity labels are inconsistent: a missing null check is "critical" on one PR and "low" on another. The prompt says "rate each issue as critical, high, medium or low". What is the best fix?

- **A.** Define each severity level with a concrete code example of what belongs in it, so that every rating is anchored to examples.
- **B.** Reduce the scale to only two levels, "important" and "minor", and let Claude decide for itself which of the two applies each time.
- **C.** Have a second Claude call re-rate every issue, and keep the higher of the two severity ratings whenever the two calls disagree.
- **D.** Ask Claude to explain its reasoning before giving each severity, without defining the levels any more precisely in the prompt.

**Q43.** A PR changes 22 files in the inventory service. The single-pass review gives detailed comments on the first few files, very little on the rest, and misses that two files now disagree on an API's response format. How should the review be restructured?

- **A.** Run the same single-pass review three times and combine the results, keeping any issue that appears in at least two of the three runs.
- **B.** Keep the single pass, and require developers to split every large PR into smaller ones first.
- **C.** Review each file in its own focused pass for local issues, then run a separate integration pass for cross-file problems.
- **D.** Keep the single pass, but use a model with a larger context window, so that all 22 files fit easily alongside the review instructions.

**Q44.** The nightly job generates code changes and then, in the same Claude Code session, asks Claude to review what it just wrote. Reviews almost never find problems, but humans later find bugs in about one in five changes. What is the best change?

- **A.** Ask the same session to rate its confidence in the code from 1 to 10, and send anything below 8 to a human for review.
- **B.** Ask the same session to review its code twice, the second time paying particular attention to edge cases and error handling.
- **C.** Ask the same session to review the code before it writes it, by first describing every bug it intends to avoid making.
- **D.** Review the generated code in a separate Claude Code instance that hasn't seen the generation session's reasoning.

**Q45.** To cut costs, a teammate proposes moving both the pre-merge PR review (which blocks merging until it finishes) and the nightly test generation to the Message Batches API. What is the best response?

- **A.** Use batches for the nightly test generation, which can wait, but keep the pre-merge review that blocks merging synchronous.
- **B.** Move only the pre-merge review to batches, because it runs more often, and keep the nightly job synchronous so it finishes on time.
- **C.** Keep both synchronous, because batch requests cannot include the tool definitions that either of the two jobs needs.
- **D.** Move both to batches, since the 50% saving is worth an occasional delay, and developers can merge without waiting for the review.

## Scenario D: structured data extraction

You're building a pipeline that extracts structured data from insurance claim documents: claim forms, repair estimates, medical invoices and handwritten notes. Claude returns data through tool use with JSON schemas; the results feed a claims system that pays out automatically below a set amount, so mistakes cost real money.

**Q46.** Your schema has `claim_type` with `enum: ["vehicle", "property", "medical"]`. About 4% of documents are other types, such as pet insurance or travel delays, and Claude squeezes them into one of the three, often "property". What schema change handles this best?

- **A.** Keep the three values, and reject every document that doesn't fit one of them, returning it to the customer to resubmit.
- **B.** Keep the three values, and add a prompt instruction telling Claude to pick whichever of the three types is the closest match.
- **C.** Remove the enum and make `claim_type` a free-text string, so Claude can write in any claim type it finds in the document.
- **D.** Add `"other"` to the enum with a separate `claim_type_detail` field, plus `"unclear"` for documents where the type genuinely can't be told.

**Q47.** A teammate says: "Now that we use strict tool use, the extracted data is guaranteed to be correct, so we can drop the validation step." Repair estimates sometimes list line items that don't add up to the stated total. Is the teammate right?

- **A.** Yes: strict mode makes Claude re-read the document until every value is correct, so validation would only repeat work already done.
- **B.** Yes: strict mode checks that every number is consistent with the others, so a total that doesn't match its line items would be rejected.
- **C.** No: strict mode guarantees the output matches the schema's structure and types, not that the values are right; semantic checks are still needed.
- **D.** No: strict mode only removes JSON syntax errors, so missing required fields and wrong types can still occur and need validation.

**Q48.** Over a month, validation failures cluster: 70% come from one insurer's repair estimates, where the total appears in a footer box that Claude often misreads. Currently each failure is just retried. What is the most useful improvement to the feedback loop?

- **A.** Record which source and layout each failure comes from, and add prompt examples for the problem footer layout.
- **B.** Stop accepting that insurer's repair estimates until they send them in a different format.
- **C.** Lower the validation threshold for that insurer, so that totals within 10% of the sum of the line items are accepted as correct.
- **D.** Raise the retry limit for every document from three attempts to ten, so that more of the failing estimates eventually pass validation.

**Q49.** Dates arrive as "03/04/2026", "4 March 26", "2026-03-04" and "March 4th". Downstream needs ISO 8601. Validation often fails on dates, and retries help only sometimes. What is the best change?

- **A.** Remove dates from the extraction schema, and have claims staff type in every date by hand from the original documents.
- **B.** Retry every failed date up to ten times with the message "invalid date, try again", and keep the first attempt that passes.
- **C.** Accept dates in any format from Claude, and convert them with a date-parsing library after extraction, without checking the results.
- **D.** State the output format in the prompt (dates as YYYY-MM-DD), with examples covering the ambiguous formats, and keep validating.

**Q50.** Claims arrive continuously, and each must be extracted within 30 hours of arrival. You want the 50% batch discount; the Message Batches API can take up to 24 hours to finish a batch. How often should you submit batches?

- **A.** Once a week, to make each batch as large as possible, which maximises the discount and reduces how many batches you manage.
- **B.** As soon as each claim arrives, one claim per batch, since that minimises waiting time and the discount applies to batches of any size.
- **C.** Every few hours, e.g. every 4 hours, so that waiting time before submission plus up to 24 hours of processing stays within 30 hours.
- **D.** Once a day, at midnight, since each batch finishes within 24 hours and the SLA allows 30 hours in total for each claim.

**Q51.** Before re-running extraction on 80,000 archived claims through the Message Batches API, the team plans to submit them all with a prompt they've just written. Past large runs needed several costly re-submissions because of prompt problems. What should they do first?

- **A.** Submit the 80,000 through the synchronous API instead, so that problems with the prompt show up sooner in the results.
- **B.** Refine the prompt on a representative sample of documents, measuring first-pass success, before submitting the full volume.
- **C.** Submit all 80,000 at once, then fix the prompt based on the failures and resubmit everything, which is cheaper at batch prices.
- **D.** Split the 80,000 into 80 batches of 1,000 and submit them all together, so that one bad batch doesn't affect the others.

**Q52.** Medical invoices come in very different layouts: some list treatments in a table, some in paragraphs, some across several pages with a summary at the end. Extraction quality varies a lot by layout. The instructions describe the fields in prose. What is the most effective improvement?

- **A.** Use a separate extraction tool for each of the three layouts, and let Claude pick the tool for each document.
- **B.** Convert every document to a single standard layout with a rule-based script before extraction, and send only that version.
- **C.** Add a detailed paragraph for each layout describing in words where the treatments and totals usually appear in it.
- **D.** Add a few examples showing correct extraction from different layouts, including one where the summary contradicts a page.

**Q53.** Some claims include a 200-page medical file. A single extraction call over the whole file misses treatments described in the middle and confuses dates between visits. How should you break down the work?

- **A.** Extract only from the first and last 20 pages, since summaries are usually at the start and end of a medical file.
- **B.** Extract per section or visit in focused passes, then run a separate pass that combines them and checks dates and totals across sections.
- **C.** Send the whole file twice in two separate calls and keep the extraction that has more treatments listed in it.
- **D.** Send the whole file in one call with a higher `max_tokens`, so that Claude has room to list every treatment from all 200 pages.

**Q54.** You move to a coordinator with specialist extraction subagents, one per document type. Each subagent extracts well, but the coordinator never checks that every document in a claim was processed, and some claims are paid with a document missing. What should the coordinator do?

- **A.** Send every document to every subagent, so that each document is processed several times and none can be missed.
- **B.** Track every document in the claim against the subagents' results, and re-dispatch or flag any document that has no result before the claim continues.
- **C.** Ask each subagent at the end of its task whether it thinks any documents were missed, and continue if they all say no.
- **D.** Nothing different: each subagent is responsible for its own documents, so missing results are each subagent's problem to solve.

**Q55.** Claims with low-confidence fields go to a human adjuster. Adjusters receive only the claim ID and "needs review", so they re-read every document from scratch, and reviews take 40 minutes on average. What should the hand-off contain?

- **A.** A free-text paragraph written by Claude summarising the claim in friendly language for the adjuster to read first.
- **B.** The full extraction log and the complete conversation history for the claim, so the adjuster has all of the information available.
- **C.** The fields needing review, each with its extracted value, the source excerpt and page, and why it was flagged.
- **D.** Only the claim ID and the payout amount, since the adjuster has to check the original documents anyway before approving.

**Q56.** Your extraction runs on Claude Haiku 5.5, which accepts forced `tool_choice`. Each claim has exactly one claim form, and `extract_claim_form` must be used on it every time, never a text reply. Which `tool_choice` setting fits?

- **A.** `{"type": "none"}`, combined with a prompt asking Claude to write the claim form's fields as JSON in its reply.
- **B.** `{"type": "auto"}`, which lets Claude decide whether a tool is needed, since it will usually choose the extraction tool.
- **C.** `{"type": "tool", "name": "extract_claim_form"}`, which forces that specific tool to be called.
- **D.** `{"type": "any"}`, which guarantees a tool call, so Claude will always choose `extract_claim_form` among the tools.

**Q57.** The extraction agent calls `lookup_policy` to check that a claim's policy number exists. When a policy number is badly formatted, the tool returns "Error", and the agent retries the same input five times. What should the tool return instead?

- **A.** A validation error, retryable only with corrected input, that says what's wrong: "policy numbers are 10 digits".
- **B.** A successful result with `policy: null`, so the agent treats the claim as uninsured.
- **C.** The same "Error" message as now, but returned only once, after which the tool refuses to accept any further calls.
- **D.** A transient error marked retryable, so that the agent waits and tries the same policy number again a little later.

**Q58.** Fields extracted with high confidence are now accepted automatically. Six months later, nobody knows whether accuracy on those auto-accepted fields has drifted, because no one looks at them any more. What should you add?

- **A.** Review of only the fields with the lowest confidence scores, since those are the ones most likely to contain errors.
- **B.** Ongoing stratified random sampling of auto-accepted fields by document type, reviewed by humans for errors.
- **C.** Nothing, since the threshold was validated when it was first set.
- **D.** A monthly prompt asking Claude to estimate how accurate its high-confidence extractions have been over the past month.

**Q59.** An auditor asks why a $3,400 payout used a treatment date of 12 March, when another page of the same claim says 21 March. Your extraction output has only the final values, with no link back to the documents. What should the extraction record from now on?

- **A.** For each field, the source document, page and a short excerpt, and a flag when sources disagree, keeping both values.
- **B.** Only the most recent date when sources disagree, since later pages of a claim usually contain the corrected information.
- **C.** Only the final value as now, plus a log of the total number of pages that were processed for each claim in the system.
- **D.** The full text of every document attached to each extracted record, so that the auditor can search it again if needed.

**Q60.** For each claim the agent calls `lookup_policy`, then `get_repair_rates`, then `extract_claim_form`, in a loop. A developer suggests ending the loop as soon as `extract_claim_form` has been called, since that's always the last step. What is the problem with this?

- **A.** None: when a tool is always used last, its call is a reliable signal that the task has finished and the loop can stop.
- **B.** The loop should instead end as soon as Claude's reply contains any text, since text means the agent has finished thinking.
- **C.** The agent may need more turns after it, e.g. to handle a tool error or a follow-up lookup; the loop should end when `stop_reason` is `end_turn`.
- **D.** None, as long as the iteration cap is also lowered to three turns, so that the loop can never run on longer than expected.

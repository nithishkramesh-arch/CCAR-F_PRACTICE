# Mock exam 2

**Fri Feb 5 · 60 questions · 120 minutes · one correct answer per question.** Don't open before Feb 5.

Write your answers in `notes/mock-2-answers.md`, then check them against [the answer key](mock-2-answers.md).

---

## Scenario A: customer support resolution agent

You're building a support agent with the Claude Agent SDK for a home-appliance retailer. It handles warranty claims, billing questions and order problems through MCP tools: `get_customer`, `lookup_order`, `check_warranty`, `issue_store_credit` and `escalate_to_human`. The goal is high first-contact resolution with the right escalations.

**Q1.** Complex billing disputes need 9 or 10 tool rounds. Your loop stops after 8 iterations and returns whatever Claude has written, so customers get half-finished answers. What's the best fix?

- **A.** Lower the limit to 5 iterations, so that the agent learns to finish its work faster in every conversation.
- **B.** Stop on `end_turn`, and keep a much higher iteration cap only as a safety backstop that raises an error when it is hit.
- **C.** Keep the 8-iteration limit, but add a prompt asking Claude to solve every dispute within 8 steps or fewer.
- **D.** Remove the iteration limit entirely, because Claude always reaches `end_turn` eventually on its own.

**Q2.** To decide when the agent is done, your loop checks whether Claude's text contains the word "resolved". Some conversations stop early; others never stop. What should the loop check instead?

- **A.** Whether the text contains any one of a longer list of completion words, such as "resolved", "done" or "fixed".
- **B.** Whether Claude's reply contains any text block at all, which means it has started to answer the customer.
- **C.** Whether the reply is longer than a set number of characters, which suggests a full answer was written.
- **D.** The `stop_reason` field on each response: continue the loop on `tool_use`, and finish the task on `end_turn`.

**Q3.** In about 5% of conversations, the agent calls `lookup_order` before verifying the customer with `get_customer`, and shows order details to the wrong person. What's the most reliable fix?

- **A.** A gate in code that blocks `lookup_order` until `get_customer` has returned a verified customer for this conversation.
- **B.** A stronger system-prompt rule stating that verification must always come first, with two examples of the right order.
- **C.** A classifier that removes `lookup_order` from the tool list whenever the message doesn't mention an order.
- **D.** An instruction asking customers to give their email address at the very start of every conversation.

**Q4.** One backend returns order status as numbers (1 to 4) and another as words. The agent sometimes tells customers a delivered order is "still processing". What's the most reliable fix?

- **A.** A system-prompt table explaining what each numeric status code means, placed near the tool descriptions.
- **B.** Few-shot examples in the system prompt showing the agent translating each numeric code correctly into words.
- **C.** A PostToolUse hook that converts every status into one standard set of words before Claude sees the tool result.
- **D.** A new `explain_status` tool that the agent can call whenever it isn't sure what a status code means.

**Q5.** A customer raises three issues. The agent verifies the customer separately for each issue, tripling the calls and asking the customer for their email three times. What should change?

- **A.** Escalate any conversation with more than two issues to a human, because repeated verification makes multi-issue conversations too slow and repetitive for the agent.
- **B.** Ask the customer to raise one issue per conversation, so verification only happens once.
- **C.** Skip verification for the second and third issues, because the first one already passed.
- **D.** Verify once, then investigate the three issues with that shared customer context before replying.

**Q6.** Policy forbids store credit above $100 for accounts less than 30 days old. A clear prompt rule still fails in about 3% of cases. Where should the rule be enforced?

- **A.** In a PreToolUse hook on `issue_store_credit` that denies these cases and tells the agent to escalate.
- **B.** In the system prompt, repeated at the start and the end, with several examples of new accounts being refused.
- **C.** In a weekly report that lists store credits given to new accounts, so that managers can find and reverse any that broke the rule.
- **D.** In a PostToolUse hook that tells the agent afterwards whenever a large credit went to a new account.

**Q7.** A customer returns the next day to continue yesterday's conversation. Overnight, two of their orders shipped and one refund completed, so yesterday's tool results are now wrong. What's the best way to continue?

- **A.** Resume yesterday's session as it is, since Claude will notice the changes when the customer mentions them.
- **B.** Fork yesterday's session, and continue the conversation in the fork with all of the old tool results.
- **C.** Start a fresh session, inject a structured summary of the case facts, and look the orders up again.
- **D.** Resume yesterday's session and ask the customer to explain everything that has changed overnight.

**Q8.** The system prompt says: "Always check the order first." Tool descriptions are clear, yet the agent calls `lookup_order` even for password and account questions. What's the most likely cause?

- **A.** The model is too small to reliably tell account questions apart from order questions, so it falls back on the tool that matches the most common type of request.
- **B.** The keyword-sensitive system-prompt line is overriding the tool descriptions; review and reword it.
- **C.** The `lookup_order` description is too long, so Claude reads it before the other tools.
- **D.** The tools are listed in the wrong order in the API request, with `lookup_order` placed first.

**Q9.** A customer claims a warranty on a product bought 26 months ago; the warranty lasts 24 months. What should `check_warranty` return?

- **A.** A business error with `isRetryable: false` and a customer-friendly explanation of the 24-month warranty.
- **B.** A transient error, so the agent waits and then tries the warranty check again a little later.
- **C.** An empty success result, so the conversation can move on to the customer's other questions.
- **D.** A permission error, so the agent stops processing the claim and sends the case to a human, who can decide whether an exception to the warranty period is possible.

**Q10.** Every conversation must start by identifying the customer. Sometimes Claude replies with a greeting instead of calling `get_customer`. How can you guarantee the first step is a `get_customer` call?

- **A.** Put `get_customer` first in the list of tools sent with each request to the API.
- **B.** Set `tool_choice` to `any` on every request in the conversation, including follow-ups.
- **C.** Force `get_customer` with `tool_choice` on the first call, then continue with `auto`.
- **D.** Add "always identify the customer first" to the start of the system prompt, with an example conversation that begins with a get_customer call.

**Q11.** In long sessions with several open issues, the agent mixes up details, such as quoting issue A's refund amount for issue B. What's the best fix?

- **A.** Summarise the conversation more often, so that the history stays short and each issue's details are restated clearly in the most recent summary.
- **B.** Keep each issue's facts (order ID, amount, status) in a separate structured layer sent every turn.
- **C.** Ask the customer to restate the order number each time they switch between their issues.
- **D.** Limit each conversation to a single open issue, and ask the customer to start a new chat.

**Q12.** A customer asks to transfer their warranty to a relative who received the product as a gift. Your warranty policy doesn't mention transfers at all. What should the agent do?

- **A.** Refuse the request, because transfers aren't listed as something the policy allows.
- **B.** Approve the transfer, because the policy doesn't say that transfers are forbidden.
- **C.** Ask the customer to read the policy and decide for themselves whether it applies.
- **D.** Escalate to a human agent, because the policy is silent on this specific request and the agent can't decide it.

**Q13.** A customer says "This is ridiculous" about a late delivery. The agent acknowledges it and offers a delivery-fee refund, which it can process. The customer replies: "No. I want to talk to a person." What should the agent do now?

- **A.** Offer a larger refund, since the customer is probably still unhappy with the amount.
- **B.** Explain once more why the agent's offer is the fastest way to solve the problem.
- **C.** Escalate now, because the customer has clearly repeated their preference to speak with a human.
- **D.** Continue investigating the delivery problem before deciding whether to escalate.

**Q14.** A colleague suggests escalating whenever the agent's self-reported confidence drops below 0.7. Which of these is the **least** reliable escalation signal?

- **A.** The customer explicitly asking to speak to a person rather than the agent.
- **B.** The agent's own self-reported confidence score for the conversation.
- **C.** The policy being silent or ambiguous about the customer's request.
- **D.** The agent being unable to make any meaningful progress on the issue.

**Q15.** Your system prompt contains a long policy document. The key rule on refund limits sits in the middle, and the agent often overlooks it. What helps most?

- **A.** Repeat the refund rule several times throughout the middle of the policy document.
- **B.** Switch to a model with a larger context window, so the whole policy document fits comfortably and every section, including the middle, gets the same attention.
- **C.** Shorten every other section of the policy so that the document is half its length.
- **D.** Put a summary of the key rules at the start, and organise the document under clear section headers.

---

## Scenario B: developer productivity with Claude

You're building developer tools with the Claude Agent SDK. The agent helps engineers explore unfamiliar codebases, understand legacy systems, generate boilerplate and automate repetitive tasks. It uses the built-in tools (Read, Write, Edit, Bash, Grep, Glob) and connects to MCP servers.

**Q16.** Engineers ask the agent open questions like "How does billing talk to the ledger?" The next useful step always depends on what the last step found. Which design fits?

- **A.** An agentic loop where Claude chooses the next tool based on what it has found so far.
- **B.** A fixed sequence that always runs Grep, then Read, then a summary, in that order for every question.
- **C.** A single call that sends the whole codebase to Claude and asks the question all at once.
- **D.** A pre-configured pipeline with a separate fixed step for each kind of question engineers ask.

**Q17.** To save time, your module-analysis subagents now pass results directly to each other through shared files. Since then, failures go unnoticed and nobody can trace what happened. What's the best fix?

- **A.** Add more detailed logging inside each subagent, saved alongside the shared files.
- **B.** Route all subagent communication back through the coordinator, so it can log and handle every error consistently.
- **C.** Add a fifth subagent whose only job is to watch the shared files for errors.
- **D.** Have each subagent retry whenever the shared file it reads looks incomplete.

**Q18.** You ask a module-analysis subagent to "continue yesterday's analysis of the payments module". It starts from scratch. Why?

- **A.** The subagent's tools were changed overnight, so its earlier work became invalid.
- **B.** Subagents only keep memory of work done earlier on the same day, so analysis started yesterday has expired and must be repeated from the beginning.
- **C.** The coordinator needs a larger model to pass memory between its subagents.
- **D.** Subagents don't remember their own earlier runs; the findings must be passed in the prompt.

**Q19.** An engineer asks the agent to "add type hints across our 300-file legacy codebase". What approach should the agent take?

- **A.** Map the structure, find the high-impact modules, plan by priority, and adapt as dependencies appear.
- **B.** Process all 300 files in alphabetical order, applying the same approach to every file.
- **C.** Load all 300 files into one prompt and ask Claude to add every type hint at once.
- **D.** Ask the engineer to first list every module and function that needs type hints, in priority order, so the agent can follow that list from start to finish.

**Q20.** You need to generate the same boilerplate (config, health check, Dockerfile, tests) for 12 new microservices. The steps are identical for each. Which approach fits best?

- **A.** Dynamic decomposition, letting the agent discover new steps for each service as it works.
- **B.** A coordinator with one subagent per service, each deciding its own steps freely.
- **C.** A fixed sequence of focused steps (prompt chaining), run the same way for each of the services in turn.
- **D.** One single prompt asking for all 12 services and all their files at the same time.

**Q21.** Yesterday the agent explored a large repository and built up useful context. Overnight, a major merge changed about 40% of the files. What's the best way to continue?

- **A.** Resume the session and continue, because Claude will notice the changed files itself.
- **B.** Resume the session and list every file that changed, asking it to re-read each one before answering further questions about the repository.
- **C.** Fork the session from yesterday's state and continue the exploration in the fork.
- **D.** Start a fresh session and inject a structured summary of yesterday's key findings.

**Q22.** Your coordinator has two subagents: `code-explorer` (description: "Explores code") and `doc-writer` (description: "Writes things"). It often sends exploration tasks to `doc-writer`. What's the first fix?

- **A.** Rewrite each `AgentDefinition` description to say clearly what the subagent does and when to use it.
- **B.** Merge the two subagents into one, so the coordinator never has to choose between them.
- **C.** Add a keyword router in code that sends any task containing words like "explore", "find" or "trace" to the explorer, and everything else to the writer.
- **D.** Give the coordinator a larger model so it can guess better from the short descriptions.

**Q23.** The agent can run Bash commands. It must never run anything that connects to the production database, whatever the engineer asks. What's the right mechanism?

- **A.** A system-prompt rule listing the production database hosts and connection strings the agent must never connect to, under any circumstances.
- **B.** A weekly review of the agent's Bash history to spot any production connections.
- **C.** A PreToolUse hook on Bash that denies commands matching production connection patterns.
- **D.** A PostToolUse hook that warns the engineer after any production command has run.

**Q24.** The agent's "explain this legacy system" reports keep missing two modules. Logs show every subagent did its assigned module well, but the coordinator assigned only 5 of the system's 7 modules. Where's the root cause?

- **A.** The subagents' searches are too narrow to discover the two missing modules by themselves.
- **B.** The coordinator's decomposition is incomplete: it never assigned the two modules to any subagent at all.
- **C.** The synthesis step drops modules when its context is too full to include them all.
- **D.** The report writer needs an instruction to always check for modules that were missed.

**Q25.** An engineer asks the agent to find every file named `*.config.json`, which are spread across many folders. Which tool fits?

- **A.** Glob, with the pattern `**/*.config.json`, run from the repository root.
- **B.** Grep, searching every file for the word "config" inside it.
- **C.** Read, opening each folder's files one by one to check their names.
- **D.** Bash, running `ls` in the root folder of the repository.

**Q26.** An engineer wants to know where the error message "Invalid tenant ID" is raised in the codebase. Which tool fits?

- **A.** Glob, with the pattern `**/*tenant*`, to find files with "tenant" in their name.
- **B.** Read, opening the files in the `errors` folder one at a time.
- **C.** Grep, searching file contents for the text "Invalid tenant ID".
- **D.** Bash, running the full test suite to trigger the error and then reading the stack trace to find the line that raised it.

**Q27.** The agent's Edit call fails because the line `retries = 3` appears in six places in the same file. What should it do?

- **A.** Retry the identical Edit call until it eventually succeeds.
- **B.** Include more surrounding lines to make the match unique, or Read the file and Write the corrected version.
- **C.** Use Bash to delete the file and recreate it from memory.
- **D.** Report to the engineer that the file can't be changed safely by the agent, and suggest that the engineer edits all six occurrences of the line by hand.

**Q28.** Your team built an MCP code-search tool that understands symbols and returns linked results. The agent keeps using Grep instead. What should you do first?

- **A.** Remove Grep from the agent's built-in tools for this repository, so that it has no choice but to use the team's MCP code-search tool for every search.
- **B.** Move the MCP server from project scope to user scope for every engineer.
- **C.** Add a rule to CLAUDE.md telling the agent that Grep is not allowed in this repository.
- **D.** Improve the MCP tool's description to explain its capabilities and what it returns that Grep can't.

**Q29.** Your monorepo has 15 packages. Each package's maintainers want Claude Code to follow different subsets of the shared standards documents. What's the most maintainable setup?

- **A.** One root CLAUDE.md that contains every standard for every package, organised in sections.
- **B.** A copy of the relevant standards pasted directly into every package's own CLAUDE.md file, so that each package's file is complete and readable on its own.
- **C.** Each package's CLAUDE.md uses `@import` to include only the standards files relevant to it.
- **D.** All standards placed in each developer's user-level CLAUDE.md on their own machine.

**Q30.** An engineer wants the agent to add one new endpoint following an existing, well-established pattern in a single file. Which mode fits?

- **A.** Plan mode, with a full design review of the endpoint before any code is written.
- **B.** Direct execution, making the change in the one file by following the existing pattern.
- **C.** Plan mode with the Explore subagent, to map the whole codebase first.
- **D.** Plan mode, followed by a second plan to double-check the first one.

---

## Scenario C: Claude Code for continuous integration

You're integrating Claude Code into your CI/CD pipeline. It runs automated code reviews, generates tests and comments on pull requests. Developers will only keep using it if feedback is actionable and false positives are rare.

**Q31.** A script needs to read Claude Code's review findings and post each one as an inline comment on the pull request. What should the CI command use?

- **A.** The default text output, with a prompt asking Claude to format each finding on its own line as file, line number, severity and message, separated by tabs.
- **B.** `--append-system-prompt`, with an instruction to keep every finding on a single line.
- **C.** `--max-turns 1`, so that the output stays short enough for the script to parse.
- **D.** `--output-format json` with `--json-schema`, so findings come back in a fixed, parseable structure.

**Q32.** You want the CI reviewer to keep Claude Code's default behaviour, plus your team's extra review focus. Which option fits?

- **A.** `--append-system-prompt`
- **B.** `--system-prompt`
- **C.** `--json-schema`
- **D.** `--output-format json`

**Q33.** On a very large pull request, the CI review ran for hours and cost $40 before someone cancelled it. What prevents this in future?

- **A.** A note in CLAUDE.md asking CI runs to finish quickly and keep their costs low.
- **B.** `--max-turns` and `--max-budget-usd` on the CI command, so each run stops itself at a fixed limit.
- **C.** `--output-format json`, so that the output is shorter and cheaper to produce.
- **D.** Running the review only on pull requests with fewer than 10 changed files.

**Q34.** Every time a developer pushes a new commit, the CI reviewer posts the same comments again. What's the best fix?

- **A.** Delete all of the reviewer's earlier comments on the pull request before each new review runs, so that only the latest set of comments is ever visible.
- **B.** Run the reviewer only once, on the first commit of each pull request.
- **C.** Lower `--max-turns` so that each review produces fewer comments in total.
- **D.** Include the prior findings in context and instruct the reviewer to report only new or still-unaddressed issues.

**Q35.** You want automated review to flag missing input validation but ignore import ordering. These rules should apply only to code review, not to other Claude Code tasks. Where do they belong?

- **A.** In REVIEW.md, the repository's instructions for code review.
- **B.** In the project CLAUDE.md, which applies to every Claude Code task, under a section clearly marked as review-only.
- **C.** In each developer's user-level CLAUDE.md file.
- **D.** In a `.claude/rules/` file with a `paths:` pattern for all files.

**Q36.** A CI job uses one Claude Code session to generate a feature, then asks the same session to review it. The review rarely finds problems that humans later catch. What's the better design?

- **A.** Ask the same session to review the code again, much more critically this time, listing at least five possible problems before deciding whether any of them are real.
- **B.** Enable extended thinking in the same session before it reviews its own code.
- **C.** Review the code in a separate, independent instance without the generator's context.
- **D.** Skip automated review for generated code, since the same model wrote it carefully.

**Q37.** The CI test generator keeps creating its own test data, ignoring the team's shared fixtures, and writes low-value tests. What should you change?

- **A.** Ask the test generator to write fewer tests, so that each one is higher quality.
- **B.** Run the test generator less often, only on major releases of the product.
- **C.** Switch the test generator to a larger model, which has more general knowledge of testing practices and is more likely to discover the shared fixtures on its own.
- **D.** Document the testing standards, valuable-test criteria and available fixtures in CLAUDE.md.

**Q38.** The CI reviewer ignores conventions that work fine when developers run Claude Code on their own machines. The conventions are in each developer's `~/.claude/CLAUDE.md`. What's the fix?

- **A.** Move the conventions into the project's CLAUDE.md, committed to the repository.
- **B.** Copy each developer's user-level file onto the CI machine before every run.
- **C.** Pass the conventions with `--system-prompt`, replacing the default instructions.
- **D.** Add the conventions to the JSON schema used for the review output.

**Q39.** Database migration files live in `db/migrations/` and in `services/*/migrations/`. They share strict conventions, which should load only when Claude edits migrations. What's the best setup?

- **A.** A CLAUDE.md file inside every migrations folder, kept in sync by hand.
- **B.** A section in the root CLAUDE.md describing the migration conventions.
- **C.** A `.claude/rules/` file with `paths:` globs matching both migration locations.
- **D.** A skill that developers run before they edit any migration file.

**Q40.** A developer pastes CI findings into Claude Code one at a time. The fix for the validation finding keeps breaking the fix for the error-message finding, and the other way round. What should they do?

- **A.** Keep fixing them one at a time, alternating between the two findings, until a version is reached where both the validation and the error messages pass.
- **B.** Describe both findings together in one detailed message, explaining how they interact.
- **C.** Fix only the more serious finding and ignore the other one for now.
- **D.** Rewrite the whole module from scratch to remove both findings at once.

**Q41.** The reviewer flags missing docstrings on dozens of private helper functions in every pull request. Developers have started ignoring all of its comments. What's the best prompt change?

- **A.** Explicit criteria listing what to report (bugs, security) and what to skip, such as docstrings on private helpers.
- **B.** An instruction to report only the findings it is highly confident about, in every category, and to leave out anything it considers a matter of taste.
- **C.** An instruction to be more conservative about which findings it reports to developers.
- **D.** A limit of three comments per pull request, keeping the ones it thinks matter most.

**Q42.** You added "only report high-confidence findings" to the review prompt, but false positives barely changed. Why?

- **A.** The instruction needs to be repeated at both the start and the end of the prompt.
- **B.** The model ignores instructions that mention confidence unless they are in capitals.
- **C.** General confidence instructions don't improve precision; specific categorical criteria do.
- **D.** The review needs a larger context window to apply the confidence instruction properly.

**Q43.** The same kind of issue is labelled "critical" in one run and "minor" in the next. What makes severity consistent?

- **A.** Asking the reviewer to think more carefully before assigning any severity level.
- **B.** Defining each severity level in the prompt with concrete code examples.
- **C.** Removing severity levels from the review output entirely.
- **D.** Running each review three times and averaging the severities assigned, so that one unusual run can't decide an issue's severity.

**Q44.** Reviewers want to know which automated findings most need a human look. What's the best addition to the review pipeline?

- **A.** Send every finding to a human, so nothing is ever missed by the automated review.
- **B.** Sort findings by the length of their description, reviewing the longest ones first.
- **C.** Show only the first five findings of each review to the human reviewers.
- **D.** A verification pass where the model reports a confidence for each finding, used to route review attention.

**Q45.** Which of these CI workflows is the best fit for the Message Batches API?

- **A.** A pre-merge security check that must pass before developers can merge.
- **B.** A review that posts comments while the developer waits on the pull request.
- **C.** A nightly job that generates extra tests for the whole codebase and reports them the next morning.
- **D.** An agent that must call a lookup tool in the middle of each review.

---

## Scenario D: structured data extraction

You're building a system that extracts data from customer documents (insurance claims, medical receipts, repair estimates), validates it against JSON schemas, and sends it to a claims system. Accuracy matters, and edge cases must be handled gracefully.

**Q46.** Every extraction passes JSON schema validation, but some put the repair cost in the deductible field. What does this tell you?

- **A.** The JSON schema is broken: it needs stricter number types and value ranges for each cost field, so that a repair cost can't be accepted as a deductible.
- **B.** Schemas stop syntax errors, not semantic ones; you need validation and retry with feedback.
- **C.** tool_use is unreliable and should be replaced with a prompt asking for JSON.
- **D.** The model is too small to understand insurance documents properly.

**Q47.** Some claim documents are genuinely ambiguous about the claim type, and the extractor forces them into the closest category. What schema change helps?

- **A.** Make the claim type a free-text field, so that any description of the claim can be entered, including detailed explanations for unusual or ambiguous cases.
- **B.** Remove the claim type from the schema, and let the claims team decide.
- **C.** Make the claim type required, so Claude must always choose a category.
- **D.** Add an `"unclear"` value to the claim-type enum for genuinely ambiguous documents.

**Q48.** Dates arrive as "05/03/26", "March 5th" and "2026-03-05", and the extracted values are inconsistent. The schema already defines the field as a string. What should you add?

- **A.** Format normalisation rules in the prompt, such as "write all dates as YYYY-MM-DD", alongside the schema.
- **B.** A stricter schema that rejects any extracted date not already written as YYYY-MM-DD, so that inconsistent formats are caught and retried automatically.
- **C.** A separate extraction tool for each date format that appears in the documents.
- **D.** A retry loop that repeats until two runs return the same date for a document.

**Q49.** Which failure is a retry with error feedback **most** likely to fix?

- **A.** The policy number appears only in a separate document you didn't provide.
- **B.** A date was written as "5th March" instead of the required YYYY-MM-DD.
- **C.** The document doesn't mention a repair shop, but the field is required.
- **D.** The patient's diagnosis is in a scanned page that wasn't included.

**Q50.** What should a retry request contain to give Claude the best chance of correcting a failed extraction?

- **A.** The same prompt as the first attempt, sent again without any changes.
- **B.** Only the validation error message, without the document or the earlier answer.
- **C.** A note asking Claude to be much more careful this time and to check every field against the document, together with the original prompt sent once again.
- **D.** The original document, the failed extraction and the specific validation errors.

**Q51.** Repair estimates use informal measurements like "a few panels" and "about a metre of trim". Extraction of quantities is inconsistent, despite detailed instructions. What helps most?

- **A.** Few-shot examples showing how to extract informal measurements, including when to return null.
- **B.** A rule that every quantity must be a whole number greater than zero.
- **C.** A retry loop that repeats until the quantity fields are no longer empty.
- **D.** A larger model, because informal language like "a few panels" is too ambiguous for a small model to turn into consistent quantities, whatever the prompt says.

**Q52.** Your extraction needs to call a policy-lookup tool partway through each document, then continue. You want to move it to the Message Batches API to save cost. What's the problem?

- **A.** Batches can't use tool definitions at all, so extraction tools won't work.
- **B.** Batches only accept one request at a time, so there are no savings to gain.
- **C.** A batch request can't execute a tool mid-request and continue with the result.
- **D.** Batches require every document to be shorter than a single page.

**Q53.** The extraction agent was given 15 tools, including email and calendar tools "just in case". Its choice of extraction schema has become unreliable. What's the best fix?

- **A.** Add few-shot examples showing which extraction tool to use for each document type, while keeping the other tools available for edge cases.
- **B.** Switch to a larger model that can handle choosing between many tools.
- **C.** Sort the tools so that the extraction tools appear first in the list.
- **D.** Remove the tools the extraction agent doesn't need, keeping only its own few.

**Q54.** The claims system rejects some records because the claim number already exists. Your tool reports this as a generic failure, and the pipeline retries the same record repeatedly. What should the tool return?

- **A.** A business error with `isRetryable: false` and a clear description of the duplicate claim number.
- **B.** A transient error, so the pipeline waits longer before retrying the same record, giving the claims system time to clear any temporary duplicate-number conflicts.
- **C.** An empty success result, so the pipeline moves on to the next record.
- **D.** A permission error, so the pipeline stops processing all further records.

**Q55.** A single `process_document` tool handles extraction, summarising and fraud checks, and it's unclear what it returns in each case. What's the best redesign?

- **A.** Make its description much longer, listing all three jobs, what triggers each one, and the exact output format for extraction, summaries and fraud checks.
- **B.** Add a `mode` parameter, and let Claude guess the right mode for each document.
- **C.** Split it into focused tools, such as `extract_claim_fields`, `summarize_claim` and `check_fraud_signals`, each with clear inputs and outputs.
- **D.** Replace it with a general-purpose tool that runs any Python code Claude writes.

**Q56.** With `tool_choice` set to `auto`, the extractor sometimes replies with a plain-text summary instead of calling one of the three extraction tools. What should you set?

- **A.** `tool_choice` forced to the most common extraction tool on every request.
- **B.** `tool_choice` `any`, so Claude must call one of the extraction tools.
- **C.** No tools, with a prompt asking for JSON output instead.
- **D.** `tool_choice` `auto` again, with a stronger instruction to use tools.

**Q57.** The extractor is 97% accurate overall, and the team wants to stop human review of high-confidence results. What should you check first?

- **A.** Accuracy broken down by document type and by field, to find weak segments.
- **B.** The overall accuracy figure across only the most recent month of documents, to confirm the 97% still holds after the latest prompt changes.
- **C.** How many documents the human reviewers currently process each day.
- **D.** Whether customers have complained about any errors in recent weeks.

**Q58.** Reviewers can check only 5% of extractions. How should those 5% be chosen?

- **A.** A completely random 5% of all documents, chosen fresh every day, so that every document type has an equal chance of being checked by a reviewer.
- **B.** The longest documents, since they contain the most fields to extract.
- **C.** Low-confidence fields (with calibrated thresholds) and documents with ambiguous or contradictory content.
- **D.** The most recent documents, since they reflect the current prompt best.

**Q59.** How should you set the confidence threshold below which extractions go to human review?

- **A.** Pick 0.9, because it's a common default for confidence thresholds.
- **B.** Calibrate it against a labelled validation set where the correct answers are known.
- **C.** Ask the model which threshold it thinks is the most appropriate to use.
- **D.** Start the threshold at 0.5 and raise it a little whenever a customer complains about an extraction error, until complaints stop arriving.

**Q60.** After human review of high-confidence extractions is reduced, how do you keep detecting new kinds of errors?

- **A.** Rely on customers to report any errors they notice in their claims.
- **B.** Review only the documents whose confidence falls just below the threshold, since those are the cases most likely to contain any new kinds of error.
- **C.** Wait until the overall accuracy figure falls before checking again.
- **D.** Keep stratified random sampling of high-confidence extractions across document types.

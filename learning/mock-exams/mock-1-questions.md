# Mock exam 1

**Tue Feb 2 · 60 questions · 120 minutes · one correct answer per question.** Don't open before Tue Feb 2.

Write your answers in `Notes/mock-1-answers.md`, then check them against [the answer key](mock-1-answers.md).

---

## Scenario A: customer support resolution agent

You're building a support agent with the Claude Agent SDK for an online electronics store. It handles returns, billing disputes and account issues through custom MCP tools: `get_customer`, `lookup_order`, `check_shipment`, `process_refund` and `escalate_to_human`. The target is 80%+ first-contact resolution, while escalating the cases that truly need a person.

**Q1.** Your agent loop ends a turn as soon as Claude's response contains any text block. In testing, about one reply in ten tells the customer "Let me check that order for you" and then stops, even though the same response also contains a `tool_use` block for `lookup_order`. What should the loop do instead?

- **A.** Branch on `stop_reason`, running the requested tools and calling Claude again while it is `tool_use`, because only `end_turn` means the answer is finished.
- **B.** Add a system-prompt rule that Claude must never write any text in a response that also requests a tool, so that text means the turn is done.
- **C.** Run each `tool_use` block in the response, then end the turn immediately and show the customer the raw tool output alongside Claude's text.
- **D.** Continue ending on text, but scan it for "let me check" and similar phrases and continue the loop when one appears.

**Q2.** Store policy says a refund may only be issued after `check_return_window` has confirmed the item is eligible. Logs show the agent sometimes calls `process_refund` directly when a customer insists the item is "definitely within 30 days". Refunds are irreversible. What is the most reliable fix?

- **A.** Move the eligibility rule to the very top of the system prompt in bold, and add two few-shot examples where the agent checks the window before refunding.
- **B.** Describe the eligibility rule inside `process_refund`'s tool description, so Claude sees it at the point of refunding.
- **C.** Lower the model temperature so the agent follows the documented order of tool calls more consistently.
- **D.** In code, refuse `process_refund` with an explanatory error until `check_return_window` has returned eligible for that order.

**Q3.** Finance now requires that no refund above $250 is ever issued without a manager. The agent runs on the Agent SDK, and `process_refund` is an MCP tool on a server registered as `billing`. Which implementation enforces this rule while still letting the agent help the customer?

- **A.** A system-prompt rule stating the $250 limit, repeated at the end of the prompt, with an example of an over-limit refund being escalated to a manager.
- **B.** A PreToolUse hook on `mcp__billing__process_refund` denying amounts over $250, telling the agent to escalate.
- **C.** A PostToolUse hook matched to `mcp__billing__process_refund` that adds a warning to the result whenever the refunded amount turns out to be above $250.
- **D.** Removing `process_refund` from the agent completely, so that each refund of any size is escalated and handled by a manager in the helpdesk.

**Q4.** `lookup_order` returns dates as Unix timestamps, `check_shipment` returns them as `DD/MM/YYYY`, and the billing tool returns ISO 8601. The agent sometimes tells customers the wrong delivery date. You want every date the agent reasons about to be ISO 8601, without changing the three backend services. What should you do?

- **A.** A PreToolUse hook on the three tools that rewrites each tool's input so the backend is asked to return its dates in ISO 8601 format next time.
- **B.** A PostToolUse hook on the three tools that returns `additionalContext` reminding Claude which date format each of the three tools happens to use for its dates.
- **C.** A PostToolUse hook on the three tools that converts each date to ISO 8601 and returns the result as `updatedToolOutput`.
- **D.** A table in the system prompt describing the three date formats and asking Claude to convert each one to ISO 8601 before using it in a reply.

**Q5.** When the agent escalates, the human agent receives only the last customer message. They keep asking customers to repeat everything, and satisfaction scores for escalated cases have dropped sharply. The human cannot see the agent's conversation. What should change?

- **A.** Instruct the agent in the system prompt to write a friendly and thorough summary of the case into the existing free-text `reason` field when escalating.
- **B.** Make `escalate_to_human` attach the full conversation transcript and every raw tool result, so the human has all of the available information on file.
- **C.** Reduce escalations by raising the agent's own refund and account-change limits, so that fewer cases ever need to be handed over to a human agent.
- **D.** Make `escalate_to_human` require structured fields for the customer ID, open issues, actions taken, root cause and a recommended next step.

**Q6.** A customer returns the next morning to continue yesterday's refund dispute. You could resume yesterday's session, but overnight the warehouse processed the return and the order status changed. Yesterday's session holds an old `lookup_order` result saying "awaiting return". What is the best approach?

- **A.** Resume yesterday's session as it is, because it already contains the full context of the dispute and saves the agent from repeating any of its tool calls.
- **B.** Start a new session seeded with a short summary of yesterday's case and decisions, so the agent fetches the current order status instead of the stale one.
- **C.** Start a fresh session with no context at all, and ask the customer to explain the whole dispute again so that every detail is accurate.
- **D.** Fork yesterday's session with `fork_session=True` to get its context with refreshed tool results.

**Q7.** The support agent has a tool named `get_status`. It returns an account's status (active, suspended, closed), and its description is "Gets the status". When customers ask "what's the status of my order?", the agent calls `get_status` with the customer's email and tells them their account is active. What is the best fix?

- **A.** Make `get_status` also return the customer's latest order, so whichever status the customer meant, the answer is in the tool result.
- **B.** Add a router in front of the agent that rewrites the customer's word "status" into "order status" whenever an order number appears anywhere nearby.
- **C.** Rename it to `get_account_status` and say in its description that it reports account standing only, and that order questions belong to `lookup_order`.
- **D.** Add a line to the system prompt telling the agent that the word "status" in a customer message refers to an order, not to the account.

**Q8.** Your MCP server's `process_refund` tool catches every exception and returns `{"isError": true, "message": "Refund failed"}` as the tool's normal JSON output. The agent often tells customers their refund went through when it didn't. What is the correct fix?

- **A.** Retain the JSON output, but change the message to a longer, friendlier sentence so that Claude is more likely to notice and report that the refund did not succeed.
- **B.** Raise the exception out of the tool instead of catching it, e.g. with a bare `raise`, so the agent run stops and the customer sees a technical error page.
- **C.** Keep the JSON output, and add a system-prompt rule telling Claude to check every tool's output for an `isError` key before replying.
- **D.** Set the MCP `isError` flag on the tool result itself, with `errorCategory`, `isRetryable` and a clear message in its content.

**Q9.** `get_customer` sometimes times out under load. Today the tool returns an empty list when that happens, the same as when no customer matches. The agent then tells real customers "we can't find an account with that email". How should the tool report the two situations?

- **A.** Return a non-retryable permission error in both cases, so the agent escalates to a human.
- **B.** Return the empty list only when the search ran and found no match; on a timeout return an error result marked transient and retryable.
- **C.** Return a validation error in both cases, so the agent asks the customer to check their email.
- **D.** Return the empty list in both cases, and retry `get_customer` three times on any empty list.

**Q10.** To save time, the team gave the support agent the internal `adjust_inventory` and `apply_store_credit` tools used by the warehouse team. Since then the agent has occasionally changed stock levels while answering customer questions. What is the best change?

- **A.** Keep every tool, but rename `adjust_inventory` to `warehouse_only_adjust_inventory` so the name itself signals that it is not a support tool.
- **B.** Retain each tool, and add a strongly worded system-prompt instruction that `adjust_inventory` must only ever be used for warehouse tasks, never for customers.
- **C.** Give the support agent only the tools its role needs, because it can't misuse a tool it doesn't have, and leave `adjust_inventory` with the warehouse agent.
- **D.** Retain every tool, and set `tool_choice` to `auto` so that Claude decides for itself which of the tools fit each case.

**Q11.** In long disputes, the agent sometimes quotes the wrong refund amount near the end. The conversation history is summarised automatically when it gets long, and the original order total of $1,249.50 is often summarised as "about $1,200". What is the best fix?

- **A.** Have the agent re-ask the customer for the order total near the end of each long dispute.
- **B.** Keep exact amounts, dates and order IDs in a separate case-facts block that is never summarised and is included at the start of the prompt on every call.
- **C.** Tell the summariser to keep numbers exact, with an example that preserves a dollar amount.
- **D.** Turn off automatic summarisation completely (the whole conversation then stays in context exactly as written), however long the dispute becomes.

**Q12.** `lookup_order` returns about 40 fields per order (warehouse codes, audit IDs, carrier internals). In multi-order conversations, the agent's context fills quickly and it starts confusing details between orders. Only status, expected date, total and return eligibility matter for support. What should you do?

- **A.** Ask the agent in the system prompt to ignore the fields it doesn't need, and to focus only on the status, expected date, total and return eligibility.
- **B.** Trim each `lookup_order` result to the fields support needs before it goes into the conversation, and record those per order so orders stay separate.
- **C.** Switch to a model with a larger context window, so that all 40 fields for each order in the conversation can be kept in full without running out of room.
- **D.** Call `lookup_order` only once per conversation, for the first order mentioned, and ask the customer to start new chats for any further orders they have.

**Q13.** A customer writes: "I don't want to talk to a bot. Put me through to a person." The agent currently replies "I can help with that! Could you share your order number so I can look into it first?" What should the agent do?

- **A.** Escalate straight away with a summary of what is known so far; asking for a person is reason enough.
- **B.** Ask the customer to rate their frustration on a scale from 1 to 10, and escalate automatically only if the score they give is 7 or higher.
- **C.** Explain politely that a human agent will take much longer, and offer to try one more time before escalating, to protect first-contact resolution.
- **D.** Investigate the order first, so that the human receives a fully diagnosed case, and escalate only if the agent then finds it cannot solve the problem.

**Q14.** A customer says "I'm Priya Sharma, cancel my order". `get_customer` returns three accounts named Priya Sharma in different cities, each with an open order. The agent currently picks the account whose most recent order was placed last. What should it do instead?

- **A.** Escalate every case with several matching accounts to a human agent, as identity questions are too risky for the agent to handle alone.
- **B.** Cancel the open order on all three matching accounts, then reinstate the two that the customer says were not theirs once they reply and confirm it.
- **C.** Continue choosing the most recent account, since it is the most likely match, and mention in the reply which city's account the agent decided to act on.
- **D.** Ask the customer for an identifier that picks out one account, such as the order number or the email address, before taking any action on any of the orders.

**Q15.** A customer asks the agent to match a competitor's lower price. The refund policy covers price drops on the store's own website within 14 days and says nothing about competitors. The agent currently refuses, quoting the 14-day rule. What is the best behaviour?

- **A.** Escalate to a human with the details, because the policy is silent on competitor prices and the agent shouldn't invent a decision in either direction.
- **B.** Refuse the request, because anything the policy doesn't explicitly allow should be treated as forbidden in order to protect the store's margins.
- **C.** Approve the price match, because the customer is asking in good faith and a small refund is cheaper than the cost of a human escalation.
- **D.** Ask the customer to look for a matching lower price on the store's own website instead, so the existing 14-day policy can be applied.

## Scenario B: multi-agent research system

You're building a research system with the Claude Agent SDK. A coordinator agent delegates to specialised subagents: a web-search agent, a document-analysis agent, a synthesis agent and a report-writing agent. It produces cited reports for an internal strategy team, who must be able to check every claim.

**Q16.** Logs show the web-search and document-analysis agents often research the same sub-question in parallel, for example both summarising the same industry report, while other parts of the topic get no coverage at all. Each subagent is doing its own job well. Where is the fix?

- **A.** In the model choice: switch both subagents to a larger model, so they notice the overlap.
- **B.** In the synthesis agent: have it remove duplicated findings before writing, so the overlap no longer shows up in the final report the strategy team reads.
- **C.** In the coordinator, which should give each subagent a distinct, non-overlapping slice of the topic and check coverage before synthesis.
- **D.** In each subagent's prompt: tell it to check whether another subagent has already researched a source before it starts working on that source itself.

**Q17.** For every request, the coordinator runs all four subagents in a fixed order. A user asks only "summarise this 10-page PDF I've attached", and the system still runs web searches and produces a full report. What should the coordinator do instead?

- **A.** Decide which subagents each request actually needs, here only document analysis, instead of always running the whole fixed pipeline of four.
- **B.** Retain the fixed order, and tell the web-search agent to return immediately, doing nothing, whenever the request already mentions an attached PDF document.
- **C.** Add a classifier subagent in front that labels each request before it enters the fixed pipeline.
- **D.** Keep the fixed order, but run the four subagents in parallel so that the unneeded steps finish sooner.

**Q18.** Reviewers find that final reports sometimes answer only part of the original question, even though every subagent completed its assigned task successfully. What change best addresses this?

- **A.** Have the report-writing agent add a disclaimer stating that the report may not cover each aspect of the question the user originally asked.
- **B.** Have each subagent return longer, more detailed findings, so the synthesis agent has more material to work with on every part of the topic.
- **C.** Have the coordinator run the whole pipeline a second time on the same question and merge both reports, so that the gaps are much less likely to repeat.
- **D.** Have the coordinator compare the synthesis against the original question, and send targeted follow-up tasks for gaps before the report is written.

**Q19.** The synthesis agent's reports often contain claims with no source, even though the web-search agent returned a URL and date for every finding. The coordinator's entire brief to the synthesis agent is: "Combine the research findings into key themes." What is the most likely cause?

- **A.** The synthesis agent's model is too small to remember sources across a long task, and needs to be swapped for the largest available model.
- **B.** The synthesis agent has too few tools; it needs `WebSearch` and `WebFetch` so that it can look up a source for each claim it writes.
- **C.** Subagents don't share the coordinator's context, so a brief that contains no findings leaves the synthesis agent nothing to cite.
- **D.** The web-search agent's results were too long, so they were trimmed before reaching the synthesis agent and the sources were lost in the trimming.

**Q20.** The coordinator starts the four research subagents for a topic one at a time, waiting for each to finish before starting the next, although their tasks are independent. A run takes about 12 minutes. How can it finish faster without changing what each subagent does?

- **A.** Give each subagent a lower `max_turns` limit, so that each one stops earlier and the four sequential runs add up to less total time.
- **B.** Have the coordinator request all four independent subagent tasks in one response, so they run in parallel.
- **C.** Merge the four into one large subagent that has all of their tools, so only one run is needed per topic.
- **D.** Move the four subagents onto the Message Batches API, which processes many independent requests together and so returns results faster.

**Q21.** You define the subagents with `AgentDefinition`. The coordinator keeps choosing the document-analysis agent for web research, although its `prompt` says clearly "you only analyse documents you are given". What should you change first?

- **A.** Its `prompt`, adding the same sentence three more times in capital letters, so that the rule about only analysing given documents is impossible to miss.
- **B.** Its `tools`, removing each tool it has, so it cannot do any research at all, even if the coordinator keeps sending it web research tasks.
- **C.** Its `model`, choosing a larger model, so it refuses web research tasks more reliably when the coordinator sends them to it by mistake.
- **D.** Its `description`, which the coordinator reads to choose a subagent, so it should say the agent analyses provided documents and doesn't do web research.

**Q22.** Two workflows are being designed: (1) every Monday, the same five-step competitor summary: fetch the news, extract mentions, classify, summarise, format; (2) open-ended questions such as "what's changing in AI regulation in Asia?". Which design fits each?

- **A.** Adaptive decomposition for (1), so it can react to each week's news, and a fixed prompt chain for (2), so open questions get a predictable structure.
- **B.** Adaptive decomposition for both, because a coordinator that plans its own steps will produce better results than a fixed sequence of prompts.
- **C.** A fixed prompt chain for (1), whose steps are known in advance; adaptive decomposition for (2), where the next step depends on what is found.
- **D.** A fixed prompt chain for both, because a fixed sequence of steps is cheaper to run and easier to test than letting a coordinator plan its own work.

**Q23.** For a topic with 40 source documents, the coordinator gives the document-analysis agent a single task: "analyse all 40 documents and report the key findings". Findings from the first documents are detailed; the last fifteen get one line each. What decomposition fixes this?

- **A.** Retain the single task, but raise `max_tokens` for the document-analysis agent, so it has room to write detailed findings for all 40 documents.
- **B.** Retain the single task, but reverse the order of the documents on alternate runs, so that each document gets detailed attention about half of the time.
- **C.** Keep the single task, and add "give every document equal attention" to the prompt, with an example showing detailed findings for every document.
- **D.** Analyse the documents in focused small passes so that each gets full attention, then run a separate pass that compares findings across documents.

**Q24.** The coordinator's loop ends either on `end_turn` or after 50 iterations. A reviewer suggests also ending it whenever the coordinator's latest text contains the phrase "final report", because that would save a few iterations on most topics. What is the best response?

- **A.** Accept: phrase detection is a reliable completion signal, because the coordinator consistently uses the phrase "final report" when it finishes its work.
- **B.** Decline, and instead end the loop as soon as each subagent has been called at least once, because then all of the research has been done.
- **C.** Accept the change, and also lower the iteration cap from 50 to 10 so that runs finish within a predictable number of iterations.
- **D.** Decline, because the loop should end on `stop_reason`, with the iteration cap kept as a safety net, not on phrases that appear in the model's text.

**Q25.** The web-search subagent hits occasional one-off timeouts that succeed on a second try. Today every timeout goes straight back to the coordinator, which re-plans the whole research step, and runs take twice as long as they should. How should failures be handled?

- **A.** Have the subagent return an empty result whenever a search times out, so the coordinator never has to re-plan and the run continues without delay.
- **B.** Let the subagent retry transient failures itself, and report to the coordinator only what it still can't resolve, with what it tried and any partial results.
- **C.** Have the coordinator retry the entire subagent task from the start whenever any of its calls times out, to keep the subagent as simple as possible.
- **D.** Have the subagent stop the whole research run whenever a timeout happens, so no report is ever built on incomplete search results.

**Q26.** The document-analysis agent has `analyze_content` ("Analyses content") and `analyze_document` ("Analyses a document"). It picks between them almost at random. In fact one extracts tables and figures, the other summarises text. What is the best fix?

- **A.** Remove `analyze_content`, and have `analyze_document` also extract tables on request.
- **B.** Rename them for what they do, such as `extract_tables_and_figures` and `summarise_text`, and describe each one's input, output and boundaries clearly.
- **C.** Keep both names, and add a few-shot example to the agent's prompt showing it choosing `analyze_document` whenever it is given a full report.
- **D.** Retain both names, and list the more commonly needed tool first in the tool list, as Claude tends to prefer the first matching tool.

**Q27.** Your internal knowledge base is exposed as an MCP server. Logs show the agents making many exploratory `search_kb` calls at the start of every task, just to find out which collections exist. What is the best way to reduce these calls?

- **A.** Move the knowledge base out of MCP and paste the full text of each collection into each agent's system prompt at the start of every task.
- **B.** Cap `search_kb` at three calls per task in code, so the agents must choose more carefully which searches really matter.
- **C.** Expose the list of collections as an MCP resource, so agents can read the catalogue directly instead of discovering it through searches.
- **D.** Add a sentence to `search_kb`'s description asking agents to search less often, and to stop exploring the knowledge base once they find any results.

**Q28.** Two subagents report different figures for the same statistic: one says AI tools are used by 61% of music producers (a 2026 survey of 800 producers), the other says 34% (a 2023 estimate). The synthesis agent picks 61% and drops the other. What should it do instead?

- **A.** Report both figures with their sources, dates and methods, and note the conflict, since the difference may reflect change over time.
- **B.** Average the two figures and report 47.5%, so the report presents one single balanced number for the strategy team to plan and work with.
- **C.** Leave the statistic out of the report completely, because two disagreeing sources mean that neither of them can be trusted at all.
- **D.** Retain only the newest figure, and remove the older one silently, because more recent data is always more accurate than earlier data.

**Q29.** To catch errors, the report-writing agent is asked at the end of its own conversation to "review your report for unsupported claims". It almost always concludes the report is fine, yet reviewers keep finding claims with no source. What is the best change?

- **A.** Run the review in a separate, independent instance that sees only the finished report and its sources, without any of the writer's reasoning.
- **B.** Have the same agent rate its own review's confidence from 1 to 10, and rewrite anything scoring below 8.
- **C.** Ask the same agent to start its review by listing each claim it wrote in the report, and then to mark each claim as either supported or unsupported.
- **D.** Ask the same agent to review its report three times in a row, looking harder each time.

**Q30.** The report writer formats citations inconsistently: sometimes inline links, sometimes footnotes, sometimes a source name with no date. The system prompt says "cite sources clearly". The strategy team needs one exact format. What is the most effective fix?

- **A.** Add two or three short examples showing the exact citation format, so that the edge case of a source with no date is covered too.
- **B.** Add a long paragraph describing the citation format in words, covering where the name, date and link go, with no worked examples.
- **C.** Add the citations afterwards, using a regular expression that searches the report text for source names.
- **D.** Change the instruction to "cite every source very clearly and consistently", and put it in bold at the very top of the system prompt.

## Scenario C: code generation with Claude Code

Your team of eight uses Claude Code for code generation, refactoring, debugging and documentation in a Python monorepo with `services/`, `packages/` and `infra/` folders. You're responsible for the team's Claude Code configuration: CLAUDE.md files, rules, commands and skills, and for coaching people on when to plan and when to just ask for the change.

**Q31.** A new developer says Claude Code ignores the team's rule "use the shared `db_session` fixture in every test". Everyone else gets it. You find that the rule was added months ago by a senior engineer, who is the only person whose sessions reliably follow it. Where is the rule most likely written, and what should you do?

- **A.** In a `CLAUDE.local.md` that was committed by mistake. Delete that file, then ask each developer to re-add the rule in their own local copy.
- **B.** In the root `CLAUDE.md`, which only loads when you start Claude Code from the repository root folder. Tell everyone to launch Claude Code from there.
- **C.** In that engineer's `~/.claude/CLAUDE.md`, which only they load; move it to the project `CLAUDE.md`.
- **D.** In the project `CLAUDE.md`, but new developers' clients cache an old copy of it. Ask the new developer to reinstall Claude Code and clone the repository again from scratch.

**Q32.** Your root `CLAUDE.md` has grown to 900 lines covering API conventions, deployment, testing and money handling. Developers working on `packages/web` complain that Claude keeps applying the money-handling rules to UI code. You want each package to get only the standards that apply to it. What should you do?

- **A.** Copy the full 900-line file into every package folder and delete the sections that don't apply there, so each package ends up with its own complete and separate copy of the rules.
- **B.** Retain the single root file, and add a sentence at the top of the money-handling section saying "these rules apply to billing code only, never to UI code".
- **C.** Split the root file into four smaller root files, `CLAUDE-api.md`, `CLAUDE-deploy.md` and so on, so Claude loads only the topic it needs.
- **D.** Move each topic into its own file, and have each package's `CLAUDE.md` import only the topics that apply to it, so billing alone imports `@docs/money-handling.md`.

**Q33.** A developer asks why Claude Code didn't follow the rules in `packages/billing/CLAUDE.md` during a session in which she only discussed the overall architecture and never opened a billing file. She thinks the file is broken. What is the right explanation?

- **A.** A subfolder's `CLAUDE.md` loads at startup, so the file must contain a syntax error; run `/memory` to find and fix the broken line.
- **B.** A subfolder's `CLAUDE.md` is ignored unless the root `CLAUDE.md` imports it with `@packages/billing/CLAUDE.md`, so she needs to add that import line there.
- **C.** A subfolder's `CLAUDE.md` is only read by the `/init` command when it first sets up a project; after that, only the root file is ever loaded.
- **D.** A subfolder's `CLAUDE.md` loads only once Claude works with files in that folder, so it wasn't in context during an architecture-only discussion.

**Q34.** The team has a shared `/release-notes` skill in `.claude/skills/`. One developer wants a version that also lists every changed dependency, which the rest of the team doesn't want. How should she get her version without affecting anyone else?

- **A.** Add a second `SKILL.md` containing only her extra instructions inside the shared skill's folder.
- **B.** Add a `paths:` field to the shared skill's frontmatter that points at her home folder, so the dependency section only runs on her machine.
- **C.** Edit the shared skill in `.claude/skills/` to add the dependency list, and ask teammates who don't want it to ignore that part of the output.
- **D.** Copy the skill to `~/.claude/skills/` under a different name, such as `release-notes-deps`, and change only her copy.

**Q35.** Your `/map-module` skill reads dozens of files to describe how a module works. After running it, developers find their main conversation full of file listings, and later answers in the same session get noticeably worse. They only need the final 20-line summary. What change to the skill fixes this?

- **A.** Add `allowed-tools: Read, Grep` to the skill's frontmatter, so it can only read files and cannot produce output from any other tools.
- **B.** Add `context: fork` to the skill's frontmatter, so it runs in its own context and only the summary returns.
- **C.** Add a final instruction asking the skill to delete its earlier exploration messages from the conversation once it has written the summary.
- **D.** Add an `argument-hint` to the frontmatter, so developers pass a module and fewer files are read.

**Q36.** You added `.claude/rules/terraform.md` with tagging rules for `infra/terraform/`. Developers working only on Python services report that Claude keeps mentioning Terraform tagging in unrelated sessions. The file contains only a heading and the rules, with no frontmatter. What is the most likely cause and fix?

- **A.** Claude Code caches rule files per machine, so each Python developer must clear the cache and restart Claude Code to stop the rules loading.
- **B.** A rule file without `paths` frontmatter loads in every session; add `paths: ["infra/terraform/**/*"]` so it loads only for Terraform files.
- **C.** The rule is too short for Claude Code to scope automatically; rules under a few lines load everywhere, so expand it with more detail.
- **D.** Rule files load in each session by design, so the tagging rules belong in a project `CLAUDE.md` section that tells Claude when to apply them.

**Q37.** Everything under `infra/terraform/` must follow strict tagging and naming rules. A colleague proposes a `paths:` rule; another proposes `infra/terraform/CLAUDE.md`. Both would work today. Which statement best describes when the rule approach is clearly the better choice?

- **A.** When the files that need the rule are spread across many folders, because a glob can match them all while a folder's `CLAUDE.md` covers only that folder.
- **B.** When the rule is longer than 200 lines, because a `CLAUDE.md` file has a hard size limit and Claude Code refuses to load files above it.
- **C.** When Claude must follow the rule with no exceptions, because path rules are enforced by Claude Code like permission settings, not just read as instructions.
- **D.** When the rule must stay secret from developers, because rule files are hidden from `/memory` while each `CLAUDE.md` file is listed there.

**Q38.** You need to move the whole monorepo from a homegrown logging helper to the standard `logging` module. It touches about 60 files, three services log in slightly different ways, and nobody is sure which call sites depend on the helper's custom fields. How should you approach this in Claude Code?

- **A.** Start in plan mode, letting Claude explore the call sites and propose an approach, and review the plan before any edit is made.
- **B.** Ask for the change directly one file at a time, approving each edit, so the migration naturally takes shape as Claude works through all of the files.
- **C.** Ask for the change directly with "replace the logging helper everywhere", then review the resulting diff file by file and fix anything that looks wrong.
- **D.** Start in plan mode and ask Claude to write the full plan to a document, then close the session and make all of the edits by hand to stay in control.

**Q39.** A developer is in plan mode for every request, including one-line fixes such as "the date in this error message is formatted wrong; use ISO 8601". Each fix now takes several minutes of reading a plan for a change whose cause is already clear. What should you advise?

- **A.** Ask directly for small, well-understood changes, and keep plan mode for complex or uncertain ones.
- **B.** Switch to an auto-approve permission mode, so plan mode's plans are accepted automatically without needing to be read by the developer each time.
- **C.** Keep using plan mode for everything, because planning produces better code, and the extra time is a cost worth paying on every change.
- **D.** Batch several unrelated one-line fixes into a single plan-mode request, so the cost of reading one plan is spread across all of the fixes together.

**Q40.** You've asked Claude three times to "convert these log lines into structured records properly". Each attempt gets some formats right and others wrong, in a different way each time. The input formats are varied and messy. What is the most effective next step?

- **A.** Describe the output format in a longer paragraph of prose, listing each field's name and meaning in more detail than in the previous three requests.
- **B.** Ask Claude to rewrite the whole converter from scratch using a different parsing library, as the current approach clearly isn't working well.
- **C.** Give two or three concrete input-to-output examples that cover the tricky formats, including what to output when a field is missing.
- **D.** Repeat the same request a fourth time with "be very careful and precise" added, so Claude pays more attention to the formats it got wrong.

**Q41.** You want Claude to add caching to the product API, but you haven't decided how invalidation, stale data or cache failures should behave, and you suspect there are considerations you haven't thought of. What is the best way to start?

- **A.** Ask Claude to interview you first, asking what it needs to know about invalidation, failures and sizing before any code.
- **B.** Ask Claude for three complete cache implementations with different designs, then choose whichever one passes the most of the existing test suite.
- **C.** Ask Claude to implement a standard cache straight away, then decide on invalidation and failure behaviour once you can see how it performs in testing.
- **D.** Write the full caching specification yourself first, covering every case you can think of, and hand it to Claude only once it is fully complete.

**Q42.** A nightly job runs `claude -p "List the TODO comments that mention security, with file and line"` and a script parses the output into tickets. The script breaks often because the wording and layout of Claude's reply change from night to night. What is the most robust fix?

- **A.** Add "Always format your answer in exactly the same way as last night" to the prompt, and save last night's output in the repository for comparison.
- **B.** Make the parsing script more forgiving with fuzzy regular expressions that try several known layouts before it gives up on a reply.
- **C.** Add `--output-format json` and `--json-schema` with a schema for the findings, and have the script read the validated structured output.
- **D.** Replace `-p` with an interactive session that a developer runs each evening, so they can check the format by eye before the script parses it.

**Q43.** During a long debugging session spanning dozens of files, Claude starts suggesting fixes that contradict findings it made an hour earlier, such as re-suggesting a cause it had already ruled out. The session's context is now very full. What should you do?

- **A.** Restart without any notes and ask Claude to redo the investigation from the beginning, this time moving faster through the files.
- **B.** Switch to a model with a larger context window and paste the whole session transcript into it, so that every earlier finding is available again.
- **C.** Have Claude write its key findings to a scratchpad file, then run `/compact` or start a fresh session that begins by reading that file.
- **D.** Continue going in the same session, and repeat the earlier findings in each new message so they stay near the end of the conversation.

**Q44.** Before changing the permissions model, you need to know how authorization works across 200 files in `services/`. Asking in the main session floods it with file contents before the actual design discussion even starts. What is the best way to do the exploration?

- **A.** Paste the list of all 200 file names into the main session, and let Claude guess from the names which ones are relevant to authorization.
- **B.** Split the work by opening ten separate sessions of 20 files each, then copy each session's full output back into the main session by hand afterwards.
- **C.** Ask Claude in the main session to read all 200 files first, so each detail is available later.
- **D.** Delegate the exploration to a subagent with a precise question, and bring only its summary of the key files and flows back into the main session.

**Q45.** Yesterday you spent two hours in a Claude Code session investigating a flaky integration test, and named it `flaky-checkout-test`. The code hasn't changed since. Today you want to continue the investigation exactly where you left off. What should you do?

- **A.** Start a new session and paste in yesterday's final message, since sessions can't be reopened.
- **B.** Run `claude --resume flaky-checkout-test` to continue that named session with its full history, since nothing it found has gone stale overnight.
- **C.** Start a new session and ask Claude to recall yesterday's investigation of the flaky test from memory before continuing it.
- **D.** Run `claude --continue flaky-checkout-test`, which forks a copy of the named session so that the original stays exactly as it was yesterday.

## Scenario D: structured data extraction

You're building a system that extracts data from supplier invoices, contracts and delivery notes for a finance team. Claude returns the data through tool use with JSON schemas, the output is validated, and the results feed an accounting system that rejects malformed records. Accuracy matters more than speed for most documents.

**Q46.** About 15% of invoices have no due date. Your schema marks `due_date` as a required string, and in those cases Claude often fills in a plausible date 30 days after the invoice date. Finance has started chasing payments that were never due. What schema change best prevents this?

- **A.** Keep `due_date` as a required string, and add "never invent dates" to the field's description in the schema.
- **B.** Retain `due_date` as a required string, and reject any extraction whose due date is exactly 30 days after the invoice date.
- **C.** Make `due_date` optional and remove it from the required list, so that Claude can leave it out of the output whenever it isn't completely sure.
- **D.** Keep `due_date` required but give it the type `["string", "null"]`, so that `null` is a valid answer whenever the document has no due date printed on it.

**Q47.** Your extraction tool has a detailed `input_schema`, but about one record in 200 arrives at the accounting system with a missing required field or a number sent as a string, and is rejected. The JSON itself always parses. What change most directly addresses this?

- **A.** Switch from tool use to asking Claude for a JSON block in its text reply, which you then parse yourself and check against the same schema.
- **B.** Set `"strict": true` on the tool definition, so that the API makes the tool input follow the schema's required fields and their types exactly.
- **C.** Add a sentence to the system prompt reminding Claude that every required field must be present and that every number must be sent as a number, not as text.
- **D.** Lower the temperature to zero, so the model produces exactly the same correct structure each time it fills in the extraction tool.

**Q48.** Documents arrive unlabelled: each could be an invoice, a contract or a delivery note, and each type has its own extraction tool and schema. With `tool_choice` set to `auto`, Claude sometimes replies in prose ("This appears to be a delivery note...") instead of extracting. The model you use accepts every `tool_choice` setting. What should you set?

- **A.** Retain `auto`, and add "always respond with a tool call" to the end of the system prompt.
- **B.** `tool_choice: {"type": "any"}`, so Claude must call an extraction tool and picks the one that fits.
- **C.** Forced `tool_choice` naming `extract_invoice`, since invoices are the most common type, and send any record it gets wrong to the human review queue.
- **D.** Keep `auto`, and run each document through all three tools in turn, keeping whichever tool result has the most fields filled in.

**Q49.** Your Pydantic validator finds that an invoice's line items sum to $4,180 while `stated_total` is $4,810. The current retry sends Claude the message "That's wrong, try again". The second attempt is usually wrong in a different way. How should the retry be built?

- **A.** Send back the document, the failed extraction and the exact validation error naming both values, so that Claude can find and fix the mistake.
- **B.** Send back only the validation error, in a brand-new conversation without the document, so the model isn't distracted by the original text.
- **C.** Accept the extraction as it is, and log the mismatch for a monthly report on how often extracted totals disagree with their line items.
- **D.** Send the same request again without any feedback, up to five times, and keep whichever attempt happens to pass the validator first.

**Q50.** Some scanned delivery notes are missing the bottom third of the page, where the delivery date is printed. Your retry loop keeps asking Claude to "find the delivery date" up to five times, and the attempts either return `null` or a guessed date. What should the loop do with these documents?

- **A.** Retain retrying, and accept the first attempt that returns any date at all, so that each record leaves the pipeline with a complete set of fields.
- **B.** Accept `null` for a field the document doesn't contain and route it to a human, as retrying can't recover information that isn't there.
- **C.** Retain the five retries, but add "look very carefully at the whole page" to the prompt on each retry after the first attempt has failed.
- **D.** Increase the retry limit to ten attempts, so Claude has more chances to locate the delivery date on the scanned page each time.

**Q51.** Finance wants to know when an invoice itself is inconsistent, such as printed totals that don't match the line items, rather than having the extraction quietly "fix" the numbers. Which schema design supports this?

- **A.** Extract only the line items, and leave out the total completely, as the total can be worked out from the line items anyway.
- **B.** Extract only the printed total, and have the accounting system recalculate it from the line items when the invoice record arrives.
- **C.** Extract `stated_total` as it is printed, a separate `calculated_total` from the line items, and a `conflict_detected` flag for when the two disagree.
- **D.** Extract only a single `total` field, and instruct Claude to use the sum of the line items instead whenever the printed total looks wrong or inconsistent to it.

**Q52.** Each night you extract about 12,000 archived contracts for a search index that is rebuilt every morning; nobody waits for individual results. The same pipeline also extracts invoices that clerks upload during the day and wait for. Which processing choice fits each?

- **A.** Use the Message Batches API for both, because the 50% saving applies equally to both workloads and clerks can check back the next day.
- **B.** Use synchronous calls for the contracts, run in the evening, and the Message Batches API for the invoices clerks are waiting for.
- **C.** Use the Message Batches API for the overnight contracts, and keep synchronous calls for the invoices that clerks upload and wait for during the day.
- **D.** Use synchronous calls for both, because batch requests cannot use tool use and therefore can't produce the structured output that either of the workloads needs.

**Q53.** A batch of 5,000 contract extractions finishes with 4,880 succeeded and 120 errored. Results came back in a different order from the requests. What is the correct way to handle the results?

- **A.** Match results by `custom_id`, and resubmit only the 120 failures, after fixing whatever made them fail, such as splitting documents that were too large.
- **B.** Match results to documents by their position in the results list, then resubmit the whole batch of 5,000 so all of the results are consistent.
- **C.** Match results by `custom_id`, then resubmit the 120 failed requests exactly as they were, again and again until each single one of them has finally succeeded.
- **D.** Match results by position, then discard the 120 errored documents, since a 2.4% failure rate is within the normal range for batch processing.

**Q54.** A review step flags contract clauses that might be risky. Lawyers say most flags are noise ("this clause could be clearer"), so they've started ignoring the step completely, including its real findings. The prompt says "flag anything that might be a problem". What should change first?

- **A.** Keep the prompt, and filter out any flag whose explanation contains vague words such as "could", "might" or "clearer" before lawyers see it.
- **B.** Tell Claude to be more conservative and only report the findings it is highly confident about, without changing the categories it reports.
- **C.** Name the specific risk categories to flag and what not to flag, such as wording style, with a short example of each severity level.
- **D.** Retain the prompt, and have Claude rank all of its flags by importance, so the lawyers can stop reading partway through the list.

**Q55.** Contracts state the notice period in many ways: "90 days", "three months", "one quarter", or only in a cross-reference to a schedule. Your instructions describe the rule in prose, and the extracted `notice_days` is often wrong for the less common phrasings. What is the most effective improvement?

- **A.** Add a regular expression before extraction that converts any phrase containing "month" or "quarter" into a number of days in the contract text.
- **B.** Add a few examples that map each tricky phrasing to the output, including a cross-referenced case and one where the period is absent.
- **C.** Remove `notice_days` from the schema, and extract the notice period as free text, so whoever uses it can interpret the phrasing themselves.
- **D.** Expand the prose instructions into a full page, defining every possible unit of time and how to convert each of them into a number of days.

**Q56.** An agent with the built-in tools prepares each night's extraction run. It must find every scanned invoice in a shared folder tree whose filename matches `INV-*-2026.pdf`, then check which of them contain the phrase "credit note" in their text layer. Which tools fit the two steps?

- **A.** Grep for "INV-" across the whole tree to find the files, then Read each matching file in full to look for the phrase "credit note".
- **B.** Read the top-level folder to list its files, then Glob with the pattern "credit note" to find the invoices that contain that phrase.
- **C.** Bash with a recursive directory listing for the first step, then Edit each file with the phrase as its target text to see whether it matches.
- **D.** Glob with `**/INV-*-2026.pdf` to find the files, then Grep those files for "credit note".

**Q57.** The extraction agent has `get_vendor` and `get_supplier`, which query the same table; one was added years ago by another team. Claude splits calls between them unpredictably, and some records get the old vendor ID format. What is the best fix?

- **A.** Retain both tools, and add to each description: "this tool may be similar to another tool, so choose the most appropriate one".
- **B.** Keep both tools, and tell Claude in the system prompt to call both every time and to keep the result that has the newer ID format.
- **C.** Retain both tools, and alternate their order in the tool list from one request to the next, so each of them ends up being used about equally often.
- **D.** Keep one tool for the job with a clear description, and retire or rename the other one so that each remaining tool's purpose is distinct.

**Q58.** For each document, `extract_metadata` must run first, because its output decides which enrichment tools are useful. After that, Claude should choose freely among the enrichment tools. The model you use accepts every `tool_choice` setting. How should you configure the calls?

- **A.** Force `extract_metadata` with `tool_choice` on the first call, then switch to `auto`, because the next steps depend on what the metadata shows.
- **B.** Set `tool_choice` to `any` on every call, so that Claude calls a tool and will usually start with `extract_metadata`.
- **C.** Leave `tool_choice` as `auto` on each call, and put `extract_metadata` first in the tool list so that it is called first.
- **D.** Force `extract_metadata` on each call, so that the metadata is always fresh before each enrichment tool is chosen and called.

**Q59.** Your production model is a current Sonnet model, which rejects forced and `any` `tool_choice` with a 400 error. You still need every document to go through `extract_invoice` with output that matches its schema. What is the recommended approach?

- **A.** Switch each request to the Message Batches API, where forced `tool_choice` is accepted by every model.
- **B.** Catch the 400 error and retry the same forced `tool_choice` request with exponential backoff until the API accepts it.
- **C.** Leave `tool_choice` as `auto`, ask for `extract_invoice` in the user message, set `"strict": true` on the tool, and check that a `tool_use` block came back.
- **D.** Set `tool_choice` to `none`, and ask Claude to write the invoice JSON in its text reply, which you then parse yourself.

**Q60.** Extraction is 97% accurate overall, so the team wants to stop human review entirely. Your labelled sample shows printed invoices are 99% accurate, but handwritten delivery notes are only 72% accurate, and they are 6% of the volume. What is the best decision?

- **A.** Automate the segments that meet the bar, keep human review for handwritten delivery notes, and keep sampling each segment over time.
- **B.** Stop human review for everything, because 97% overall accuracy is well above the target, and the weak segment is only 6% of the volume.
- **C.** Retain human review for everything, because any segment below 99% shows that the whole extraction pipeline can't be trusted yet.
- **D.** Stop human review, and instead ask Claude to rate its own confidence for each field, only sending fields it rates below 5 out of 10 to a human.

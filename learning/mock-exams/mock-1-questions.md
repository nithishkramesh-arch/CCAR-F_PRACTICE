# Mock exam 1

**Tue Feb 2 · 60 questions · 120 minutes · one correct answer per question.** Don't open before Feb 2.

Write your answers in `notes/mock-1-answers.md`, then check them against [the answer key](mock-1-answers.md).

---

## Scenario A: customer support resolution agent

You're building a support agent with the Claude Agent SDK for an online electronics store. It handles returns, billing disputes and account issues through MCP tools: `get_customer`, `lookup_order`, `check_shipment`, `process_refund` and `escalate_to_human`. The target is 80% first-contact resolution, while escalating the cases that truly need a person.

**Q1.** After running the tools Claude requested, your code sends the raw tool output straight to the customer instead of calling Claude again. Customers sometimes receive JSON instead of an answer. What's the correct fix?

- **A.** Format the raw tool output as readable text before showing it to the customer.
- **B.** Add a system-prompt instruction asking Claude to always reply in plain, customer-friendly language and never to include raw tool output or JSON.
- **C.** Append the tool results to the conversation and call Claude again, looping until `stop_reason` is `end_turn`.
- **D.** Raise `max_tokens` so Claude has room to finish its answer in the first reply.

**Q2.** The agent verifies customers correctly, but sometimes refunds an order that belongs to a **different** customer when the user mistypes an order number. Refunds are irreversible. What's the most reliable fix?

- **A.** Add few-shot examples to the system prompt showing the agent checking that each order belongs to the verified customer before it issues any refund.
- **B.** Block `process_refund` in code unless the order's customer ID matches the verified customer.
- **C.** Instruct the agent in the system prompt to double-check order numbers with the customer.
- **D.** Ask the customer to confirm the order number twice before every refund request.

**Q3.** A customer writes: "My headphones arrived broken, I was charged for shipping I didn't choose, and my address is wrong on my account." The agent fixes the headphones and ends the conversation. What should change?

- **A.** The agent should split the message into separate issues, investigate each, and resolve them together in one reply.
- **B.** The agent should escalate any message that contains more than one issue to a human agent, since multi-issue cases are too complex to handle reliably.
- **C.** The agent should ask the customer to send each issue in its own separate conversation, so that each issue gets the agent's full attention.
- **D.** The agent should raise `max_tokens` so its reply has room to mention every issue.

**Q4.** Company policy now requires manager approval for any refund above $200. Compliance says this must hold in 100% of cases. Where should you enforce it?

- **A.** In the system prompt, stated clearly at the start and repeated at the end, with three examples of refunds above $200 being correctly sent for approval.
- **B.** In a nightly job that finds refunds above $200 and reverses any without approval.
- **C.** In a PostToolUse hook that warns the agent after a refund above $200 has completed.
- **D.** In a PreToolUse hook that denies refunds above $200 and tells the agent to escalate instead.

**Q5.** Human agents say escalated cases arrive as long free-text paragraphs, often missing the refund amount and what the agent already tried. What's the best fix?

- **A.** Ask the agent in the system prompt to write shorter and clearer escalation messages.
- **B.** Attach the full conversation transcript, including every tool call and result, to each escalation so the human agent can read the whole case history first.
- **C.** Make the `escalate_to_human` tool schema require structured fields: customer ID, issue, amount, actions taken, recommended action.
- **D.** Escalate earlier in each conversation, so there is less information to summarise.

**Q6.** The agent often calls `check_shipment` when customers ask about the contents of an order, and `lookup_order` when they ask where a parcel is. Both tools have one-line descriptions. What's the most effective first step?

- **A.** Rewrite both descriptions to state what each returns, its input format, an example question, and when to use the other tool instead.
- **B.** Merge both tools into a single `order_info` tool that returns both shipment and order data together.
- **C.** Add a keyword router in code that sends any message containing "where" to `check_shipment`.
- **D.** Add a dozen few-shot examples of correct tool choices to the system prompt, covering both shipment-location questions and order-contents questions in detail.

**Q7.** When the payment gateway times out, `process_refund` returns `{"error": "failed"}`, and the agent tells customers their refund "cannot be processed". Most of these refunds would succeed a minute later. What should the tool return?

- **A.** An empty success result, so the conversation can continue smoothly for the customer while the payment is retried in the background.
- **B.** A structured error marked as transient and retryable, with a readable message.
- **C.** A permission error, so the agent stops and asks a human to process the refund.
- **D.** The full stack trace of the timeout, so the agent can work out what went wrong.

**Q8.** To save effort, the support agent was given all 16 tools in the company's MCP server, including `update_inventory` and `change_price`. It has started adjusting stock levels during conversations. What's the best fix?

- **A.** Add a clear system-prompt rule saying the support agent must never change inventory levels or prices under any circumstances, even if a customer asks.
- **B.** Rename the inventory and pricing tools so they sound less relevant to support work.
- **C.** Add a confirmation step that asks the customer before any inventory change is made.
- **D.** Give the support agent only the tools its role needs, removing inventory and pricing tools.

**Q9.** A customer gives an email with no account. `get_customer` returns an error, and the agent tells the customer "our systems are down, please try later". What's wrong?

- **A.** The agent should have escalated immediately, because the lookup did not succeed.
- **B.** The agent should have retried the lookup several times with short waits in between, and only told the customer about an outage if every retry failed.
- **C.** A search that finds no account is a valid empty result, not a failure; the tool should return success with no match.
- **D.** The tool should have returned a permission error, because the customer has no account.

**Q10.** Your team wants every developer to use the same ticketing-system MCP server in Claude Code while building the agent. Each developer has their own API token. How should you configure it?

- **A.** In the project's `.mcp.json`, using `${TICKETS_TOKEN}`, with each developer setting the variable in their own environment.
- **B.** In each developer's user-level `~/.claude.json`, with their own personal token written directly into the file, so that no secrets ever enter the repository.
- **C.** In the project's `.mcp.json`, with one shared team token written directly into the file.
- **D.** In the project's `CLAUDE.md`, describing the server and the token for Claude to use.

**Q11.** Early in a long conversation a customer says "I need the replacement before my flight on Friday". Twenty turns later, after the history has been summarised, the agent offers standard 7-day delivery. What's the best fix?

- **A.** Stop summarising older turns and send the full history for every conversation.
- **B.** Keep a structured case-facts block, including deadlines and promises, outside the summary and send it every turn.
- **C.** Ask the summariser, in its own prompt, to be much more detailed when it condenses older turns, and to keep anything the customer said that sounds important.
- **D.** Remind the customer to restate any deadlines when the conversation runs long.

**Q12.** A customer's first message is: "I've had enough, put me through to a person." The agent first runs three lookups to try to solve the issue itself. What should it do?

- **A.** Investigate first, because most issues can be solved faster without waiting for a human.
- **B.** Explain the agent's capabilities and ask the customer to give it one chance first.
- **C.** Ask the customer to describe the problem in full before deciding whether to escalate.
- **D.** Escalate immediately, honouring the explicit request without investigating first.

**Q13.** `get_customer` returns two accounts for the phone number a customer gave. What should the agent do?

- **A.** Ask the customer for another identifier, such as their email or an order number.
- **B.** Choose the account with the most recent order, as it is most likely to be the account the customer is currently using.
- **C.** Escalate to a human, because ambiguous identity is too risky for the agent.
- **D.** Merge the two accounts so that future lookups return a single result.

**Q14.** Each `lookup_order` call returns over 60 fields. After a few lookups in one conversation, costs rise and the agent starts overlooking key details. What's the best change?

- **A.** Limit each conversation to a maximum of two order lookups.
- **B.** Switch to a model with a larger context window for long conversations.
- **C.** Trim each lookup result to the fields relevant to the task before adding it to the conversation.
- **D.** Add an instruction to the system prompt asking Claude to ignore any order fields it doesn't need, and to focus only on the fields relevant to the customer's request.

**Q15.** The agent escalates far too often. Analysis shows it escalates whenever a customer uses angry words, even for simple returns it could handle. What's the most effective fix?

- **A.** Add a sentiment-analysis step before every reply, so the agent can measure the customer's anger precisely and escalate only when it passes a carefully tuned threshold.
- **B.** Add explicit escalation criteria with few-shot examples, showing frustrated customers with simple issues being helped directly.
- **C.** Have the agent rate its own confidence and escalate only when it falls below 5.
- **D.** Remove the escalation tool, so the agent must always resolve cases itself.

---

## Scenario B: multi-agent research system

You're building a research system with the Claude Agent SDK. A coordinator delegates to subagents: web search, document analysis, synthesis and report writing. The system produces cited reports on business topics.

**Q16.** Simple questions like "What year was the company founded?" take two minutes, because the coordinator runs all four subagents every time. What's the best fix?

- **A.** Cache the answers to all previously asked questions in a shared store, so that repeated simple questions can be answered instantly without running any subagents.
- **B.** Remove the report-writing subagent from the pipeline entirely.
- **C.** Give every subagent a faster model to cut the total running time, keeping the full pipeline for every question so quality stays consistent.
- **D.** Have the coordinator assess each query and invoke only the subagents it needs.

**Q17.** The synthesis subagent's reports never include figures found by the document-analysis subagent. The coordinator briefs synthesis with: "Combine the results from the previous steps." What's the cause?

- **A.** The brief doesn't contain the findings; subagents don't inherit earlier results, so they must be passed in the prompt.
- **B.** The synthesis subagent lacks the document-analysis tools needed to read the figures again.
- **C.** The synthesis subagent's `max_tokens` is too low to fit the document-analysis figures.
- **D.** The subagents need an instruction in each of their system prompts telling them to share memory with each other and to refer back to what earlier subagents found.

**Q18.** The coordinator never delegates; it tries to answer everything itself. Its configuration includes `allowed_tools=["WebSearch", "WebFetch"]` and two `AgentDefinition`s. What's the most likely problem?

- **A.** The `AgentDefinition` descriptions are too short for the coordinator to choose between them.
- **B.** WebSearch should only be given to subagents, never to a coordinator agent.
- **C.** The coordinator's allowed tools don't include `"Task"`, which it needs to start subagents.
- **D.** The coordinator needs a larger model to understand that delegation is available.

**Q19.** Two web-search subagents researching "electric vehicle adoption" return almost identical findings, wasting cost. What should the coordinator change?

- **A.** Merge the two search subagents into one subagent with both sets of tools.
- **B.** Give each subagent a distinct area of the topic, such as regions or source types.
- **C.** Let both subagents finish as they do now, then add a deduplication step that compares their findings and removes any claims that appear in both result sets.
- **D.** Run the two subagents one after the other instead of at the same time.

**Q20.** Reports are usually good, but sometimes leave an important area thinly covered. What design change best addresses this?

- **A.** Have the coordinator check the synthesis for gaps, send subagents targeted follow-up queries, and re-run synthesis until coverage is sufficient.
- **B.** Have each search subagent return twice as many results on every query it runs.
- **C.** Add a final instruction to the report writer asking it to cover all areas of the topic evenly, and to write extra detail wherever the findings it received look thin.
- **D.** Run the whole pipeline twice for each topic and merge the two reports, keeping the better-covered version of each section.

**Q21.** Logs show the coordinator starts one search subagent, waits for its result, then starts the next, although the searches are independent. How do you make them run in parallel?

- **A.** Switch the subagents to the Message Batches API, so that all of the searches are submitted together and processed at the same time in a single batch job.
- **B.** Merge the subagents into one subagent that runs all the searches itself.
- **C.** Give the coordinator a larger model so that it plans faster and recognises that the searches don't depend on each other.
- **D.** Have the coordinator emit all the independent `Task` calls in a single response.

**Q22.** Subagent prompts contain a fixed 12-step research procedure. When a source has an unusual structure, subagents follow the steps rigidly and miss key information. What's the better way to brief them?

- **A.** Add more steps to the procedure covering every unusual source structure you've seen so far, so that subagents have a defined step for each kind of source they meet.
- **B.** Run each subagent twice and keep whichever result is longer.
- **C.** Give the goal and quality criteria, and let subagents adapt their approach to what they find.
- **D.** Replace the procedure with a single sentence asking them to research thoroughly.

**Q23.** For open-ended topics, a fixed pipeline (search, then analyse, then write) misses angles that only become visible after the first findings. What approach fits better?

- **A.** Add more fixed stages to the pipeline to cover more possible angles.
- **B.** Dynamic decomposition, where the coordinator creates new subtasks based on what it discovers.
- **C.** Prompt chaining in a fixed order, but with longer and more detailed prompts at each stage so that each step looks more broadly for angles the others might miss.
- **D.** Run the same fixed pipeline several times with different random seeds.

**Q24.** After a thorough research phase, you want to compare two report structures fairly, without the first attempt influencing the second. What should you do?

- **A.** Fork the session from the research baseline twice and try one structure in each fork.
- **B.** Try the first structure, then the second, in the same continuing session.
- **C.** Start two brand-new sessions with no research, one for each structure.
- **D.** Ask the report writer to describe both structures in a single reply.

**Q25.** The synthesis subagent often needs to confirm a single fact quickly. You gave it full web-search tools, and now it starts broad new research instead of synthesising. What's the best design?

- **A.** Remove every tool from the synthesis subagent and route all fact checks, however small, back through the coordinator, which can delegate them to the search subagent.
- **B.** Keep the web tools, but add a prompt rule limiting synthesis to three searches.
- **C.** Replace the web tools with a small scoped `verify_fact` tool, and route complex checks through the coordinator.
- **D.** Merge the synthesis and search subagents into one combined subagent.

**Q26.** The document-analysis subagent has a generic `fetch_url` tool, and it has started fetching unrelated web pages, including untrusted ones. What's the best fix?

- **A.** Add a system-prompt rule telling it to fetch only trusted pages.
- **B.** Log every fetched URL and review the logs every week.
- **C.** Give the web-search subagent the fetch tool instead of the analysis subagent.
- **D.** Replace `fetch_url` with a `load_document` tool that only accepts approved document URLs.

**Q27.** At the start of every task, subagents make several tool calls just to list which internal reports exist. What reduces these exploratory calls most effectively?

- **A.** Raise each subagent's turn limit so the listing doesn't eat into its work.
- **B.** Expose the report catalogue as an MCP resource that agents can read upfront.
- **C.** Add a `get_all_reports` tool that returns every report's full content at once.
- **D.** Tell subagents in their prompts to explore less before starting work.

**Q28.** The document-analysis subagent can't open 3 of 12 PDFs and returns its analysis of the other 9, marked as complete. What should it do instead?

- **A.** Report which files failed and why, what it tried, and its partial results, so the final report can mark the coverage gap.
- **B.** Stop the entire research job, because the analysis is incomplete.
- **C.** Keep retrying the 3 files with increasing waits until they open, however long it takes, so that the analysis is complete before anything is passed on to synthesis.
- **D.** Leave the 3 files out silently, because 9 of 12 is a good sample.

**Q29.** Final reports contain accurate claims but few citations, though the search subagent finds sources for everything. Where's the most likely problem?

- **A.** The report writer is using a model that is too small to handle citations.
- **B.** The search subagent is using a low-quality search engine, so the sources it returns are too weak for the report writer to cite them with confidence in the final report.
- **C.** The reports are too long, so citations are being dropped for space.
- **D.** Findings are passed between subagents as prose summaries, so claim-source mappings are lost.

**Q30.** Two credible sources give different market-share figures: 22% (2024) and 30% (2026). What should the report do?

- **A.** Report the more recent figure only, since newer data replaces older data, and mention in a footnote that an earlier source gave a lower figure for the same market.
- **B.** Average the two figures and report 26% as the best estimate.
- **C.** Report both figures with their sources and dates, noting the difference may reflect change over time.
- **D.** Leave the figure out, because the sources disagree with each other.

---

## Scenario C: code generation with Claude Code

Your team uses Claude Code daily for code generation, refactoring, debugging and documentation. You're setting up shared commands, CLAUDE.md files and team conventions, and deciding when to plan and when to execute directly.

**Q31.** You personally want Claude Code to explain every change in detail before making it. Your teammates don't want this. Where should the instruction go?

- **A.** In the project's root `CLAUDE.md`, under a section marked as optional.
- **B.** In your user-level `~/.claude/CLAUDE.md`.
- **C.** In a `.claude/rules/` file with a `paths:` pattern matching all files.
- **D.** In the project's `.claude/settings.json` permission rules.

**Q32.** Security requires that Claude Code never runs `git push --force` in this repository, for anyone. What's the right mechanism?

- **A.** A deny rule in the project's Claude Code settings permissions.
- **B.** A line in the project `CLAUDE.md` asking Claude never to force-push.
- **C.** A slash command that developers run before each push.
- **D.** A note in REVIEW.md listing force-pushes as forbidden.

**Q33.** Developers report that Claude Code follows the team conventions in some sessions but not others. What's the best first diagnostic step?

- **A.** Rewrite all the conventions in capital letters to make them stand out.
- **B.** Switch the team to a larger model for more consistent behaviour.
- **C.** Delete every CLAUDE.md file and start the configuration again.
- **D.** Run `/memory` to see which memory files are loaded in each session.

**Q34.** You want a `/scaffold` command that creates a new service in the team's standard layout, available to everyone who clones the repository. Where do you create it?

- **A.** In `~/.claude/commands/` on each developer's machine.
- **B.** In the project `CLAUDE.md`, as an instruction block.
- **C.** In `.claude/commands/` in the repository.
- **D.** In the project's `.mcp.json` as a custom tool.

**Q35.** A team skill generates documentation pages. It must never edit source code, only write files in `docs/`. Which skill setting helps enforce this?

- **A.** `allowed-tools` in the skill's frontmatter, restricting the tools available while it runs.
- **B.** `context: fork` in the skill's frontmatter, so it runs in an isolated sub-agent.
- **C.** `argument-hint` in the skill's frontmatter, naming the docs folder.
- **D.** A note in CLAUDE.md asking skills not to edit source files.

**Q36.** Developers often run the `/migrate-table` skill without saying which table, and get confusing results. What should you add?

- **A.** A `context: fork` setting so the confusing output stays isolated.
- **B.** An `argument-hint` in the skill's frontmatter, so developers are prompted for the table name.
- **C.** A default table name hard-coded into the skill's instructions.
- **D.** A CLAUDE.md rule telling developers to always name the table.

**Q37.** API handlers live in `src/api/` and also in `plugins/*/api/` across the codebase. They share conventions that should load only when Claude edits handlers. What's the best setup?

- **A.** A `CLAUDE.md` in `src/api/`, copied into every plugin's `api` folder.
- **B.** A section in the root `CLAUDE.md` describing the handler conventions.
- **C.** A skill that developers invoke before editing any handler file.
- **D.** A `.claude/rules/` file with `paths:` globs matching both handler locations.

**Q38.** A function crashes on empty input, and the stack trace points to the exact line. You need to add one null check. Which approach fits?

- **A.** Plan mode, to map every caller before making the one-line change.
- **B.** Plan mode with the Explore subagent, to search the whole codebase first.
- **C.** Direct execution.
- **D.** Rewrite the module, to remove the possibility of similar bugs.

**Q39.** You must choose between two authentication integrations with different infrastructure requirements, affecting many services. How should you start?

- **A.** Plan mode, to explore the impact of each option and design the approach before changing code.
- **B.** Direct execution with the first option, switching to the second if problems appear.
- **C.** Direct execution with a very detailed prompt that describes both options.
- **D.** Direct execution in a separate branch for each option at the same time.

**Q40.** During a multi-phase task, the discovery phase fills the main conversation with search output, and Claude runs short of context before implementation begins. What helps most?

- **A.** Restart the session after discovery and begin implementation with no notes.
- **B.** Use the Explore subagent for discovery, so the main conversation receives only a summary.
- **C.** Raise `max_tokens` so Claude can write longer replies during discovery.
- **D.** Skip discovery and start implementing straight away to save context.

**Q41.** Claude Code's refactor of a pricing module keeps breaking discount rounding, despite three prose explanations of the rule. What's the most effective approach?

- **A.** Explain the rounding rule a fourth time, in more detail and with emphasis.
- **B.** Switch to plan mode and ask Claude to think carefully about the rounding rule, listing every case it can think of before it touches the pricing module again.
- **C.** Accept the broken rounding for now, and fix it manually after every refactor until the module is stable enough to automate.
- **D.** Write tests that capture the rounding behaviour first, then iterate by sharing the failing tests.

**Q42.** You need Claude Code to convert messy address strings into a strict format, but your written description keeps being interpreted differently. What should you provide?

- **A.** A longer written description covering every rule you can think of.
- **B.** A request for Claude to ask you questions about addresses before starting.
- **C.** 2–3 concrete examples of input strings and the exact output you expect.
- **D.** A link to an external style guide for addresses to read.

**Q43.** You ask Claude Code to review a 20-file refactor in one pass. Some files get detailed comments, others none, and feedback conflicts between files. What's the best restructure?

- **A.** Review each file in its own pass, then run a separate pass for cross-file issues.
- **B.** Use a model with a larger context window for the single review pass.
- **C.** Run the single-pass review three times and keep only repeated findings.
- **D.** Ask developers to split every refactor into pull requests of 3 files or fewer.

**Q44.** You resume yesterday's Claude Code session on a bug investigation. A teammate has since changed 2 of the files it analysed. What should you do?

- **A.** Start a fresh session and re-explore the whole codebase from scratch.
- **B.** Resume the session and tell Claude exactly which 2 files changed, so it re-checks them.
- **C.** Fork the session and continue the investigation in the fork.
- **D.** Resume as normal, as Claude will notice the changes by itself.

**Q45.** Three hours into exploring a large legacy codebase, Claude Code starts giving vague answers about "typical patterns" instead of the specific classes it found earlier. What helps most?

- **A.** Ask Claude to be more specific in each answer from now on.
- **B.** Switch to a larger model for the rest of the session.
- **C.** Restart the session with no notes and explore the codebase again.
- **D.** Have Claude keep key findings in a scratchpad file and refer back to it.

---

## Scenario D: structured data extraction

You're building a system that extracts data from unstructured supplier documents (invoices, delivery notes, contracts), validates the output against JSON schemas, and passes it to downstream finance systems. It must handle edge cases gracefully.

**Q46.** The prototype asks Claude to "respond only with JSON", and about 4% of responses fail to parse. What's the most reliable fix?

- **A.** Keep the prompt as it is, and add a retry that resends any response that fails to parse, repeating until the output parses successfully as valid JSON.
- **B.** Lower the temperature so that Claude's output is more predictable and follows the JSON format more consistently on every request.
- **C.** Define an extraction tool with the schema as its input, and read the data from the tool_use block.
- **D.** Add "ONLY valid JSON" in capital letters to the start of the prompt.

**Q47.** Documents arrive without a label, and there are separate extraction schemas for invoices, delivery notes and contracts. You need guaranteed structured output. Which `tool_choice` should you use?

- **A.** `any`, so Claude must call one of the extraction tools and picks the matching one.
- **B.** `auto`, so Claude can decide whether a tool is needed at all.
- **C.** Forced selection of the invoice tool on every call, since invoices are by far the most common document type and the other schemas are rarely needed in practice.
- **D.** No tools, with a prompt asking Claude to label the document type first.

**Q48.** Many delivery notes have no purchase-order number, but your schema makes `po_number` a required string. Finance finds invented PO numbers. What's the fix?

- **A.** Remove the `po_number` field from the schema completely.
- **B.** Add a validation step that checks whether each PO number looks real, and retry the extraction whenever it doesn't match the expected PO number format.
- **C.** Ask Claude in the prompt never to make up any values.
- **D.** Make `po_number` nullable, and tell Claude to return null when it isn't in the document.

**Q49.** New expense types keep appearing and get forced into the closest existing category, which skews reports. How should the category field change?

- **A.** Replace the enum with a free-text field so any category can be entered.
- **B.** Add `"other"` to the enum, with a separate detail field describing it.
- **C.** Add every expense type you can imagine to the enum in advance, including likely future ones, so nothing is ever forced into the wrong category.
- **D.** Make the category field optional, so uncertain cases can be skipped.

**Q50.** Extractions fail Pydantic validation when dates come out as "3rd March 2026". What's the best retry design?

- **A.** Retry the same request unchanged, up to five times.
- **B.** Drop the date field from the schema to avoid the error.
- **C.** Send the document, the failed extraction and the specific validation error, asking for a correction.
- **D.** Route only the documents that contain dates to a larger, more capable model, and keep the smaller model for every other document type in the pipeline.

**Q51.** A delivery note says "terms as per master agreement". The payment terms exist only in that agreement, which isn't provided. Retries never fill the `payment_terms` field. What should you conclude?

- **A.** Retries can't help, because the information isn't in the source; mark it missing or provide the agreement.
- **B.** The retry limit should be raised, because the model needs more attempts.
- **C.** Claude should estimate typical payment terms for this kind of supplier.
- **D.** The `payment_terms` field should be made required in the schema.

**Q52.** Extracted invoices pass schema validation, but sometimes the line items don't add up to the stated total. What design catches this?

- **A.** A stricter JSON schema with tighter number types for each amount field.
- **B.** Add a prompt instruction asking Claude to double-check its arithmetic carefully, adding up the line items twice and correcting any total that doesn't match the document.
- **C.** Removing the total field and computing it downstream instead.
- **D.** Extracting `calculated_total` alongside `stated_total`, plus a `conflict_detected` flag, and comparing them in code.

**Q53.** Extraction works well for table-style invoices but often returns empty fields for invoices written as letters. Detailed instructions haven't helped. What should you add?

- **A.** A rule marking every field as required, so Claude can't leave them empty.
- **B.** Few-shot examples showing correct extraction from both table-style and letter-style invoices.
- **C.** Add a retry loop that repeats the extraction for letter-style invoices until no field comes back empty, with up to five attempts per document before giving up.
- **D.** A model with a larger context window for letter-style invoices.

**Q54.** Your validation-error summaries for the finance team vary in layout every run, despite a detailed format description. What's the most effective fix?

- **A.** A longer, more detailed format description in the prompt.
- **B.** A lower `max_tokens`, so summaries stay short and simple.
- **C.** 2–3 examples showing the exact summary layout you want.
- **D.** A request for Claude to check its format before replying.

**Q55.** Every night, 20,000 documents arrive for extraction, and results are needed by the next afternoon. You want to minimise cost. What fits best?

- **A.** The Message Batches API, after refining the prompt on a sample.
- **B.** Synchronous calls in parallel, as fast as possible each night.
- **C.** Synchronous calls one at a time through the night.
- **D.** The Message Batches API immediately, with the current untested prompt, since any failures can be resubmitted after the first run finishes.

**Q56.** Your SLA requires results within 36 hours of a document arriving, and a batch can take up to 24 hours to process. What's the longest gap you can leave between batch submissions?

- **A.** 24 hours
- **B.** 36 hours
- **C.** 6 hours
- **D.** 12 hours

**Q57.** In a batch of 8,000 documents, 120 failed because they exceeded the context limit. What's the best next step?

- **A.** Resubmit the whole batch of 8,000 with the same settings.
- **B.** Resubmit only the 120 failures, identified by `custom_id`, split into chunks.
- **C.** Collect the 120 failed documents and resubmit them unchanged in a new, smaller batch, since a second attempt often succeeds where the first one failed.
- **D.** Process all 8,000 documents again using synchronous calls, which avoid batch limits and return every result within minutes.

**Q58.** Every document must have its metadata (supplier, date, type) extracted before any enrichment tools run. How do you guarantee this ordering?

- **A.** List `extract_metadata` first in the tools array sent to the API.
- **B.** Use `tool_choice` `any` on every request in the pipeline.
- **C.** Force `extract_metadata` with `tool_choice` on the first call, then continue with follow-up turns.
- **D.** State in the system prompt that metadata must always come first.

**Q59.** A downstream validation service sometimes times out and sometimes rejects records as invalid. Your tool returns the same generic error for both, and the pipeline retries invalid records repeatedly. What's the fix?

- **A.** Return structured errors with a category and `isRetryable`, so timeouts are retried and invalid records are not.
- **B.** Remove retries completely, so no record is ever retried.
- **C.** Keep the generic error, but retry every failed record up to ten times with increasing waits before giving up and moving it to a manual review queue.
- **D.** Log both kinds of error together and review them weekly.

**Q60.** Two extraction tools, `parse_document` and `extract_document`, have near-identical descriptions, and Claude uses them interchangeably. What's the best fix?

- **A.** Keep both tools as they are, and add few-shot examples to the system prompt showing exactly which of the two tools to use for each kind of document.
- **B.** Rename and rewrite them so each has one distinct purpose, such as `extract_invoice_fields` and `extract_contract_terms`.
- **C.** Add a router in code that picks the tool based on the file extension, so that Claude never has to choose between the two tools itself.
- **D.** Keep both, since Claude will learn the difference over time.

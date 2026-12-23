# Day 11 (Tue Jan 5): Questions

Answer in your own words in `notes/`, then check: [Day 11 answers](day11-answers.md). Don't open the answers until you've written yours.

## Lesson 13 questions

*Lesson 13: Which agent gets which tools, and tool_choice*

### Check yourself

In `notes/lesson13.md`, in your own words:

1. Why does an agent with 18 tools choose worse than one with 5?
2. Explain `auto`, `any` and forced `tool_choice` with one use for each.
3. What is a "constrained tool", and why is it safer than a generic one?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Your extraction system has three schemas (invoice, receipt, contract). Documents arrive with no label, and sometimes Claude replies in plain text instead of calling any extraction tool. What should you set?

- **A.** `tool_choice` `auto`, plus a prompt asking Claude to always use a tool.
- **B.** Force the invoice tool for every document.
- **C.** `tool_choice` `any`, so Claude must call one of the extraction tools and picks the right schema.
- **D.** Remove two schemas so there's only one choice.

**Q2.** The synthesis agent in a research system has been given every web search tool "for convenience". It now launches its own broad searches instead of combining findings. What's the best fix?

- **A.** Remove the web search tools from the synthesis agent, and give it a small `verify_fact` tool for quick checks.
- **B.** Tell it in the prompt not to search the web.
- **C.** Give it even more tools so it can finish faster.
- **D.** Merge the synthesis and search agents.

**Q3.** Metadata must be extracted from every document **before** any enrichment tools run. How do you guarantee this?

- **A.** Put `extract_metadata` first in the tools list.
- **B.** Write "always extract metadata first" in the system prompt.
- **C.** Use `tool_choice` `any` on every call.
- **D.** Force `extract_metadata` with `tool_choice` on the first call, then switch to `auto` for the follow-up turns.

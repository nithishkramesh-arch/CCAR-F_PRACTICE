# Day 10 (Mon Jan 4): Questions

Answer in your own words in `notes/`, then check: [Day 10 answers](day10-answers.md). Don't open the answers until you've written yours.

## Lesson 12 questions

*Lesson 12: Tool errors that tell Claude what to do next*

### Check yourself

In `notes/lesson12.md`, in your own words:

1. Name the four error categories and give one example of each.
2. Why is "no orders found" not an error?
3. Why does a business-rule error carry both `isRetryable: false` and a customer-friendly message?

### Practice questions

For each one, pick an answer **and** write one line on why each other option is wrong.

**Q1.** Every tool in your MCP server returns `{"error": "Operation failed"}` for any problem. Logs show the agent retrying refunds that were refused by policy, five times each. What's the best fix?

- **A.** Tell the agent in the system prompt never to retry more than once.
- **B.** Return structured errors with an error category, an `isRetryable` flag and a readable message.
- **C.** Remove retries completely from the agent.
- **D.** Log every error and review them weekly.

**Q2.** A search subagent catches a timeout and returns `{"results": []}` marked as a success. What's the problem?

- **A.** Nothing: an empty list is a safe default.
- **B.** The result should be cached for next time.
- **C.** The coordinator can't tell a failed search from a search with no matches, so it can't decide to retry.
- **D.** The subagent should have crashed the whole workflow instead.

**Q3.** A customer asks for a refund on an order delivered 45 days ago; policy allows 30. What should the refund tool return?

- **A.** A transient error, so the agent tries again later.
- **B.** A permission error, so the agent stops.
- **C.** An empty success, so the agent moves on.
- **D.** A business error with `isRetryable: false` and a customer-friendly explanation of the 30-day policy.

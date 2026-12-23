# Domain 2 quiz: answers

Back to [the questions](quiz-questions.md).

**Q1: C**

Minimal descriptions are the root cause, and expanding them is the low-effort, high-value first step. A bypasses Claude's understanding and is over-engineered. B is a bigger redesign than a first step needs. D adds tokens without fixing the cause.

**Q2: A**

Structured errors let the agent choose: retry transient failures, ask the user to correct validation errors. B wastes retries on invalid cards that will never succeed. C doesn't help recovery. D hides a real failure.

**Q3: B**

Too many tools degrade selection; scoped, specialised agents with 4–5 tools each choose reliably. A doesn't fix the decision overload. C changes nothing about how Claude chooses. D duplicates the tool definitions and adds noise.

**Q4: D**

Personal or experimental servers belong in user scope, which isn't shared through Git. A shares it with the whole team. B and C hold instructions and rules, not server configuration.

**Q5: A**

The search worked; it just found nothing. That's a valid empty result, and retrying won't change it. B makes the waste worse. C goes the wrong way. D doesn't fix a misclassified result.

**Q6: C**

`any` forces a tool call while letting Claude pick the right schema for the unknown document type. A allows a text reply. B forces the wrong schema for receipts and contracts. D relies on the prompt, which can still produce text.

**Q7: B**

When a built-in tool wins over a more capable MCP tool, the MCP tool's description doesn't explain its value well enough. A removes a useful tool for everyone. C is destructive and doesn't solve the selection problem. D only changes who has the server.

**Q8: D**

Wrappers rename functions, so you must find every exported name and search for each one. A finds files by name, not callers. B wastes context. C still searches only one name.

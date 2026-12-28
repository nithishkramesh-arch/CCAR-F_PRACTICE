# Day 11 (Tue Jan 5): Lessons

Questions for today: [Day 11 questions](day11-questions.md)

**Contents**

- [Lesson 13: Which agent gets which tools, and tool_choice](#lesson-13-which-agent-gets-which-tools-and-tool_choice)

## Lesson 13: Which agent gets which tools, and tool_choice

*Exam task 2.3 · Domain 2*

### 1. The idea

Give each agent only the few tools its job needs, because more tools mean worse choices; and use `tool_choice` when you must control **whether** Claude calls a tool, or **which** one it calls first.

### 2. The analogy

A hospital. A nurse has a small, well-chosen kit for their job. They don't carry the surgeon's scalpels or the pharmacist's keys, even though both exist in the building. If they did, mistakes would follow. When a nurse needs a quick check that's usually someone else's job, like a blood sugar test, they get **one small device for that**, not the whole lab.

### 3. The picture

**Tool distribution in a research system:**

| Agent | Tools it gets | Tools it does NOT get |
| --- | --- | --- |
| Web search helper | `web_search`, `load_document` | Writing tools |
| Document analysis helper | `extract_data_points`, `summarize_content` | Web search |
| Synthesis helper | `verify_fact` (small, scoped) | Full web search |

**tool_choice, three settings:**

| Setting | What Claude must do | Use when |
| --- | --- | --- |
| `{"type": "auto"}` (default) | May call a tool, or may just answer in text | Normal conversations |
| `{"type": "any"}` | **Must** call a tool, but picks which one | You need structured output and don't know which schema fits |
| `{"type": "tool", "name": "extract_metadata"}` | **Must** call this exact tool | A specific step must run first |

A fourth setting, `{"type": "none"}`, stops Claude calling tools at all. With `any` or forced, the response starts straight with the `tool_use` block, with no explanation first.

> **Model note.** `any` and forced `tool_choice` work on Haiku 5.5, which the lesson code uses. The current Sonnet, Opus, Fable and Mythos models reject them with a 400 error. On those models, leave `tool_choice` as `auto`, ask for the tool in the message, use `"strict": true` for schema-matching input (Lesson 24), and check that a `tool_use` block came back. For the exam, answer with the three settings above.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Tool distribution** | Deciding which agent gets which tools |
| **Scoped tool access** | Each agent gets only the tools for its role |
| **Cross-role tool** | A small tool borrowed from another role for a frequent need, like `verify_fact` for the synthesis helper |
| **Constrained tool** | A narrow version of a powerful tool, like `load_document` that only accepts document URLs, instead of `fetch_url` that fetches anything |
| **tool_choice** | The API setting that controls whether and which tool Claude must call |
| **Forced tool selection** | `tool_choice` naming one tool, so Claude must call exactly that tool |

### 5. Tiny code

The three `tool_choice` settings. Save as `exercise-3-extraction/lesson13.py`.

```python
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
messages = [{"role": "user", "content": "Here is a document: ..."}]

# auto: Claude may answer in plain text instead of calling a tool
client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages,
                       tool_choice={"type": "auto"})

# any: Claude MUST call one of the tools (it chooses which)
client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages,
                       tool_choice={"type": "any"})

# forced: Claude MUST call extract_metadata, nothing else
first = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages,
                               tool_choice={"type": "tool", "name": "extract_metadata"})
# ...add first.content and the tool result to messages, then let Claude
# continue with tool_choice auto, so it can choose the enrichment tools next.
```

**Forcing the first step, then letting go:** force `extract_metadata` on the first call. On the follow-up calls, switch back to `auto`, so Claude can choose the enrichment tools based on what the metadata showed.

**A constrained tool, replacing a dangerous generic one:**

```python
def load_document(url: str) -> dict:
    """Loads a document from an approved source only."""
    allowed = (".pdf", ".docx", ".txt")
    if not url.startswith("https://docs.example.com/") or not url.endswith(allowed):
        return {"errorCategory": "validation", "isRetryable": True,     # retry only with a fixed URL
                "message": "Only PDF, DOCX or TXT documents from docs.example.com can be loaded."}
    return {"text": download(url)}
```

Sent back with `is_error` set on the tool result (Lesson 12), so Claude knows this call failed and why.

**Full runnable file:** [lesson13_tool_choice.py](code/lesson13_tool_choice.py) compares auto, any and forced on one document, then forces the first step and lets go.

### 6. Exam tips

- **Fewer tools, better choices.** An agent with 18 tools chooses worse than one with 4–5.
- Agents given tools outside their role misuse them, e.g. a synthesis agent starts doing web searches. Restrict each agent to its role.
- For a frequent cross-role need, give a **small scoped tool** (`verify_fact`) and keep complex cases going through the coordinator.
- Replace powerful generic tools with constrained ones (`fetch_url` → `load_document` that validates URLs).
- `tool_choice`: `auto` may return text; `any` guarantees **a** tool call; forced guarantees **that** tool.
- Use a forced tool to make one step run first, then process the rest in follow-up turns.

### Next

Now answer the [Lesson 13 questions](day11-questions.md#lesson-13-questions).

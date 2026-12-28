# Day 13 (Thu Jan 7): Lessons

Questions for today: [Day 13 questions](day13-questions.md). Also today: the [Domain 2 quiz](quiz-questions.md).

**Contents**

- [Lesson 15: The built-in tools: Read, Write, Edit, Bash, Grep, Glob](#lesson-15-the-built-in-tools-read-write-edit-bash-grep-glob)

## Lesson 15: The built-in tools: Read, Write, Edit, Bash, Grep, Glob

*Exam task 2.5 · Domain 2*

### 1. The idea

Claude Code and the Agent SDK come with many built-in tools; the exam focuses on six of them (Read, Write, Edit, Bash, Grep, Glob). Others include Agent (for subagents), WebSearch, WebFetch and NotebookEdit. Picking the right one, then exploring a codebase step by step instead of reading everything, is what the exam tests.

### 2. The analogy

Finding your way around a huge library.

- **Glob** is the shelf labels: "find every book whose title ends in *test*". It finds files by **name**.
- **Grep** is the index at the back of every book: "which pages mention *process_refund*?" It finds text **inside** files.
- **Read** is taking one book off the shelf and reading it.
- **Edit** is correcting one sentence with a pen. You must point at a sentence that appears **only once**, or it's unclear which one to fix.
- **Write** is replacing the whole book with a new copy.
- **Bash** is asking the librarian to run a machine, like the photocopier: running commands such as tests or `git`.

A good researcher checks the index first, then reads only the books it points to. They don't read the whole library.

### 3. The picture

Which tool for which job:

| You want to... | Use | Example |
| --- | --- | --- |
| Find files by name or extension | **Glob** | `**/*.test.tsx` |
| Find text inside files | **Grep** | Every caller of `process_refund`, an error message, an import |
| Read a whole file | **Read** | Open `billing/refunds.py` |
| Change a small, unique part of a file | **Edit** | Replace one line that appears once |
| Create a file or replace it entirely | **Write** | A new test file |
| Run a command | **Bash** | `pytest`, `git status` |

**Exploring an unfamiliar codebase, step by step:**

1. **Grep** for the entry point, e.g. `def process_refund`.
2. **Read** that file.
3. Follow its imports: **Read** only the files it actually uses.
4. Repeat until you understand the flow. Never read every file upfront.

### 4. New words

| Word | Plain meaning |
| --- | --- |
| **Glob pattern** | A filename pattern with wildcards: `*` is any text, `**` is any folders |
| **Content search** | Searching text inside files (Grep), not file names |
| **Unique anchor text** | The exact text Edit looks for; it must appear only once in the file |
| **Fallback** | The backup method when the first one fails |
| **Wrapper module** | A file that re-exports or renames functions from another file |
| **Incremental exploration** | Learning a codebase a piece at a time, guided by what you find |

### 5. Tiny code

You don't call these tools in Python yourself; Claude does. Here's what Claude's tool calls look like, so you recognise them in logs and exam questions.

```text
Glob  pattern="**/*.test.tsx"             -> every test file, wherever it lives
Grep  pattern="process_refund"            -> every file mentioning it (add output_mode="content" for the lines)
Read  file_path="billing/refunds.py"      -> the whole file
Edit  file_path="billing/refunds.py"
      old_string="LIMIT = 500"            -> must appear exactly ONCE
      new_string="LIMIT = config.REFUND_LIMIT"
Write file_path="tests/test_refunds.py" content="..."
Bash  command="pytest tests/test_refunds.py"
```

**When Edit fails:** if `old_string` appears several times, say `return None` in five places, Edit can't tell which one you mean. Either include more surrounding lines to make it unique, or fall back to **Read** the whole file, then **Write** the corrected version.

**Tracing a function through a wrapper module:**

```python
# billing/__init__.py (a wrapper)
from .refunds import process_refund as refund_order
from .refunds import process_refund as issue_refund
```

Searching only for `process_refund` misses code that calls `refund_order` or `issue_refund`. The right method:

1. **Read** the wrapper and list **every exported name**: `process_refund`, `refund_order`, `issue_refund`.
2. **Grep** for each name across the codebase.

> **Version note.** On Linux, macOS and WSL, current Claude Code leaves Grep and Glob out of the default tool set: Claude searches with `grep` and `find` through Bash instead. The exam's distinction (Grep = search file *contents*, Glob = match file *paths*) is unchanged. To see the Grep and Glob tools themselves, start Claude Code with `claude --tools "Read,Grep,Glob,Edit,Write"`.

**Try it in Claude Code (5 minutes):** in your codespace, run `claude --tools "Read,Grep,Glob,Edit,Write"` and ask "Find every place that calls stop_reason in this repo and explain each". Watch which tools it chooses, and in what order.

**Full runnable file:** [trace_aliases.py](code/lesson15_wrapper_demo/trace_aliases.py) a small codebase with a wrapper module, showing how a plain Grep misses two of three callers.

### 6. Exam tips

- **Grep** = search file **contents**. **Glob** = match file **names and paths**.
- **Edit** needs unique anchor text. When it can't find a unique match, use **Read + Write** as the fallback.
- Build understanding **incrementally**: Grep for entry points, then Read and follow imports. Don't read every file upfront.
- To trace a function through wrappers, find all exported names first, then search for each.

### Next

Now answer the [Lesson 15 questions](day13-questions.md#lesson-15-questions), then take the [Domain 2 quiz](quiz-questions.md).

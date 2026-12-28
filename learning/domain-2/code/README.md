# Domain 2: full runnable code

Each file is the complete program behind one lesson's "Tiny code" section. Lines marked `# NEW IN THIS LESSON` are what the lesson teaches. The top of every file says how to run it and what output to expect.

| Lesson | File | Needs |
|---|---|---|
| 11 | [lesson11_tool_descriptions.py](lesson11_tool_descriptions.py) | `anthropic` |
| 12 | [lesson12_structured_errors.py](lesson12_structured_errors.py) | `anthropic` |
| 13 | [lesson13_tool_choice.py](lesson13_tool_choice.py) | `anthropic` |
| 14 | [lesson14_mcp/](lesson14_mcp/) | `claude-agent-sdk`, `mcp>=2` |
| 15 | [lesson15_wrapper_demo/trace_aliases.py](lesson15_wrapper_demo/trace_aliases.py) | nothing (no API calls) |

```bash
pip install anthropic claude-agent-sdk "mcp>=2"
cd learning/domain-2/code
python lesson11_tool_descriptions.py
```

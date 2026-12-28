# Domain 1: full runnable code

Each file is the complete program behind one lesson's "Tiny code" section. Lines marked `# NEW IN THIS LESSON` are what the lesson teaches; the rest is the setup you already know from earlier lessons. The top of every file says how to run it and what output to expect.

| Lesson | File | Needs |
|---|---|---|
| 1 | [lesson01_stop_reason.py](lesson01_stop_reason.py) | `anthropic` |
| 2 | [lesson02_tool_call.py](lesson02_tool_call.py) | `anthropic` |
| 3 | [lesson03_full_loop.py](lesson03_full_loop.py) | `anthropic` |
| 4 | [lesson04_coordinator.py](lesson04_coordinator.py) | `anthropic` |
| 5 | [lesson05_briefing_sdk.py](lesson05_briefing_sdk.py) | `claude-agent-sdk` |
| 6 | [lesson06_gate.py](lesson06_gate.py) | `anthropic` |
| 7 | [lesson07_escalation.py](lesson07_escalation.py) | `anthropic` |
| 8 | [lesson08_hooks_sdk.py](lesson08_hooks_sdk.py) | `claude-agent-sdk` |
| 8 | [lesson08_normalise_loop.py](lesson08_normalise_loop.py) | `anthropic` |
| 8 | [lesson08_normalise_sdk.py](lesson08_normalise_sdk.py) | `claude-agent-sdk` |
| 9 | [lesson09_prompt_chaining.py](lesson09_prompt_chaining.py) | `anthropic` |
| 10 | [lesson10_sessions_sdk.py](lesson10_sessions_sdk.py) | `claude-agent-sdk` |

## Setup in your Codespace

```bash
pip install anthropic claude-agent-sdk
cd learning/domain-1/code
python lesson01_stop_reason.py
```

Your `ANTHROPIC_API_KEY` Codespaces secret is picked up automatically. The three `_sdk` files use `claude-agent-sdk`, which ships with Claude Code built in, so there's nothing else to install. They use the same key.

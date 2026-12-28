"""
Lesson 8 (full file, part C): a real PostToolUse hook in the Agent SDK

HOW THIS WORKS (plain language)
-------------------------------
The analogy: the translator at the kitchen hatch, now hired by the SDK
  Part B (lesson08_normalise_loop.py) cleaned results inside YOUR loop. With the Agent
  SDK there is no loop of yours, so you register the translator as a PostToolUse hook.
  The SDK calls it after every successful tool call, and Claude only sees what it returns.

The file in 4 parts
  1. A legacy lookup_order tool (same @tool + MCP-box idea as part A). It returns
     awkward values: status 2 and a Unix timestamp.
  2. normalise(): the same cleaner as part B (2 -> "shipped", timestamp -> ISO date).
  3. The hook, normalise_results(input_data, tool_use_id, context):
       - input_data["tool_response"] is what the tool returned
       - we read the JSON text out of it, clean it, and return it in
         hookSpecificOutput.updatedToolOutput, which REPLACES the result.
         (additionalContext would only ADD a note; the messy value would stay.)
       - we keep the same shape the tool returned (a dict with "content", or a list).
  4. Registration: "PostToolUse" + matcher "mcp__support__.*" (every tool in the box).
     Read it as: "AFTER any support tool succeeds, run normalise_results."

What happens when it runs
  Claude asks lookup_order(77120) -> tool returns {"status": 2, "expected": 1766188800}
  -> the hook prints before/after -> Claude receives {"status": "shipped",
  "expected": "2025-12-20"} and answers in plain words.

Remember for the exam
  PostToolUse = clean or check what comes OUT of a tool before Claude reasons about it.
  It only runs when the tool succeeds (failures go to PostToolUseFailure).

Run (needs: pip install claude-agent-sdk; it bundles Claude Code and uses ANTHROPIC_API_KEY)
  python lesson08_normalise_sdk.py

Expected output (wording will vary)
  [tool] mcp__support__lookup_order {'order_id': '77120'}
  HOOK before: {'status': 2, 'expected': 1766188800}
  HOOK after : {'status': 'shipped', 'expected': '2025-12-20'}
  ===== RESULT =====
  Order 77120 has shipped and is expected on 20 December 2025.

Run check: the HOOK after line and Claude's answer should agree (a readable date and
  status). If Claude repeats the raw number instead, the replacement wasn't applied.

Cost: under a cent.
"""

import asyncio
import json
from datetime import datetime, timezone
from typing import Any

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ClaudeSDKClient,
    HookMatcher,
    ResultMessage,
    ToolUseBlock,
    create_sdk_mcp_server,
    tool,
)


@tool("lookup_order", "Looks up ONE order by its 5-digit number. Returns status and expected date.",
      {"order_id": str})
async def lookup_order(args: dict[str, Any]) -> dict[str, Any]:
    legacy = {"status": 2, "expected": 1766188800}         # what an old system really returns
    return {"content": [{"type": "text", "text": json.dumps(legacy)}]}


support_server = create_sdk_mcp_server(name="support", version="1.0.0", tools=[lookup_order])

STATUS_NAMES = {1: "processing", 2: "shipped", 3: "delivered"}


def normalise(result: dict) -> dict:
    clean = dict(result)
    if isinstance(clean.get("expected"), int):
        clean["expected"] = datetime.fromtimestamp(clean["expected"], tz=timezone.utc).date().isoformat()
    if isinstance(clean.get("status"), int):
        clean["status"] = STATUS_NAMES.get(clean["status"], "unknown")
    return clean


# ---- NEW IN THIS LESSON: the PostToolUse hook -----------------------------------------
async def normalise_results(input_data, tool_use_id, context):
    raw = input_data["tool_response"]
    blocks = raw["content"] if isinstance(raw, dict) else raw
    try:
        data = json.loads(blocks[0]["text"])
    except (KeyError, IndexError, TypeError, json.JSONDecodeError):
        return {}                                          # not JSON we recognise: leave it alone
    clean = normalise(data)
    print("HOOK before:", data)
    print("HOOK after :", clean)
    new_blocks = [{"type": "text", "text": json.dumps(clean)}]
    return {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "updatedToolOutput": new_blocks,               # for an MCP tool: a list of content blocks
        }
    }


options = ClaudeAgentOptions(
    model="claude-haiku-5-5",
    system_prompt="You are a support agent.",
    mcp_servers={"support": support_server},
    allowed_tools=["mcp__support__lookup_order"],
    tools=[],
    hooks={"PostToolUse": [HookMatcher(matcher="mcp__support__.*", hooks=[normalise_results])]},
    max_turns=5,
)
# ---- END NEW ---------------------------------------------------------------------


async def main() -> None:
    async with ClaudeSDKClient(options=options) as client:
        await client.query("When will order 77120 arrive?")
        async for message in client.receive_response():
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, ToolUseBlock):
                        print(f"[tool] {block.name} {block.input}")
            elif isinstance(message, ResultMessage):
                print("===== RESULT =====")
                print(message.result)


if __name__ == "__main__":
    asyncio.run(main())

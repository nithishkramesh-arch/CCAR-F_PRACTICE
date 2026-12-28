"""
Lesson 8 (full file, part A): Hooks — checking every tool call (Claude Agent SDK)

What it shows
  - Your own tools are given to the SDK as an in-process MCP server named "support".
    Their full names are therefore mcp__support__<tool>, e.g. mcp__support__process_refund.
  - A PreToolUse HOOK runs in YOUR code before every matching tool call. It can deny
    the call, and its reason is sent to Claude, so Claude can switch to escalating.
  - The hook is deterministic: it blocks a $650 refund every time, whatever the prompt says.

  Part B (lesson08_normalise_loop.py) shows the other half of the lesson: cleaning up
  tool RESULTS before Claude sees them, in a hand-built Messages API loop.

Run (needs: pip install claude-agent-sdk — it bundles Claude Code and uses ANTHROPIC_API_KEY)
  python lesson08_hooks_sdk.py

Expected output (wording will vary)
  [tool] mcp__support__process_refund {'order_id': '77121', 'amount': 650}
  HOOK: denied refund of $650 (limit $500)
  [tool] mcp__support__escalate_to_human {...}
  TICKET CREATED: {...}
  ===== RESULT =====
  Your $650 refund needs approval from a team member, so I've passed it on...

Cost: a few cents.
"""

import asyncio
import json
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

MODEL = "claude-haiku-5-5"
REFUND_LIMIT = 500


# Your tools, defined for the SDK with @tool (name, description, input schema)
@tool("process_refund", "Refunds ONE order. Returns a refund reference.",
      {"order_id": str, "amount": float})
async def process_refund(args: dict[str, Any]) -> dict[str, Any]:
    ref = {"refund_reference": f"R-{args['order_id']}", "amount": args["amount"]}
    return {"content": [{"type": "text", "text": json.dumps(ref)}]}


@tool("escalate_to_human",
      "Hands the case to a human, who CANNOT see this conversation. Include every issue, "
      "what was done, and what you recommend.",
      {"customer_id": str, "issues": str, "actions_taken": str,
       "recommended_action": str, "reason_for_escalation": str})
async def escalate_to_human(args: dict[str, Any]) -> dict[str, Any]:
    print("TICKET CREATED:", json.dumps(args, indent=2))
    return {"content": [{"type": "text", "text": '{"ticket_id": "T-5001"}'}]}


support_server = create_sdk_mcp_server(name="support", version="1.0.0",
                                       tools=[process_refund, escalate_to_human])


# ---- NEW IN THIS LESSON: the hook ----------------------------------------------------
async def block_large_refunds(input_data, tool_use_id, context):
    """Runs before every process_refund call. Return {} to allow, or a deny decision."""
    amount = input_data["tool_input"].get("amount", 0)
    if amount > REFUND_LIMIT:
        print(f"HOOK: denied refund of ${amount} (limit ${REFUND_LIMIT})")
        return {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": (            # Claude reads this reason
                    f"Refunds over ${REFUND_LIMIT} need a human. "
                    "Call escalate_to_human with a hand-off summary."
                ),
            }
        }
    return {}  # empty = no objection; normal permissions apply


options = ClaudeAgentOptions(
    model=MODEL,
    system_prompt="You are a support agent. Customer C-10482 is already verified.",
    mcp_servers={"support": support_server},     # key "support" -> names mcp__support__*
    allowed_tools=["mcp__support__process_refund", "mcp__support__escalate_to_human"],
    tools=[],                                    # no built-in tools (Bash, Read...) needed here
    hooks={
        "PreToolUse": [
            # matcher = the tool's full name, so the hook only runs for refunds
            HookMatcher(matcher="mcp__support__process_refund", hooks=[block_large_refunds])
        ]
    },
    max_turns=10,
)
# ---- END NEW ---------------------------------------------------------------------


async def main() -> None:
    async with ClaudeSDKClient(options=options) as client:
        await client.query("Order 77121 arrived broken. Please refund my $650.")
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

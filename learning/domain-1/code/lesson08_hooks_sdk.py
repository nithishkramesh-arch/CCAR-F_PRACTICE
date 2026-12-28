"""
Lesson 8 (full file, part A): Hooks — checking every tool call (Claude Agent SDK)

HOW THIS WORKS (plain language)
-------------------------------
The analogy: a security guard at the kitchen door
  In Lesson 6, YOUR loop checked every tool call, because you wrote the loop.
  With the Agent SDK, the SDK runs the loop, so there's no run_tool of yours to put
  an `if` in. Instead the SDK lets you post a guard (a HOOK) at the kitchen door.
  Before any order reaches the kitchen, the guard reads the slip. If it breaks a
  rule, the guard sends it back with a note, and the kitchen never cooks it.

The file in 4 parts
  1. The tools: @tool("process_refund", "...", {"order_id": str, "amount": float})
     is the Lesson 2 tool dictionary written as a decorator above the function:
     name, description, inputs. The function returns
     {"content": [{"type": "text", "text": ...}]}, which is just the format the
     SDK wants a result in (the SDK's version of json.dumps(result)).
  2. The box: create_sdk_mcp_server(name="support", tools=[...]) puts both tools in
     a box called "support". Because of that name, the tools' FULL names become
     mcp__support__process_refund and mcp__support__escalate_to_human
     (like surname + first name). That long name matters in part 4.
  3. The guard: block_large_refunds(input_data, tool_use_id, context)
       - input_data["tool_input"] is the slip: what Claude wants to pass,
         e.g. {"order_id": "77121", "amount": 650}
       - amount over 500 -> return "deny" + a reason. Claude reads the reason
         ("needs a human, call escalate_to_human") and switches to escalating.
       - return {}       -> "no decision": the normal permission rules apply. Here
                            process_refund is pre-approved in allowed_tools, so it runs.
       You never call this function yourself. The SDK calls it.
  4. Telling the SDK where the guard stands:
       hooks={"PreToolUse": [HookMatcher(matcher="mcp__support__process_refund",
                                         hooks=[block_large_refunds])]}
     Read it as one sentence: "BEFORE a tool runs (PreToolUse), IF the tool is
     process_refund (matcher), CALL block_large_refunds (hooks)."
     The rest of `options` is setup you know: model, system prompt, allowed tools,
     and a turn limit. tools=[] turns off Claude Code's built-in tools (Bash, Read...)
     because this agent doesn't need them.

What happens when it runs
  Customer: "refund my $650" -> Claude asks for process_refund(amount=650) ->
  the guard checks: 650 > 500 -> DENY -> Claude reads the reason ->
  Claude calls escalate_to_human -> the ticket prints -> Claude tells the customer
  a human will approve it.

Remember for the exam
  A prompt ASKS Claude to follow a rule. A hook ENFORCES it, every time. It's the
  Lesson 6 gate, done the Agent SDK way. PreToolUse = check BEFORE a tool runs.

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

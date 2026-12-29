import asyncio

import anthropic
from claude_agent_sdk import ( AssistantMessage, ClaudeAgentOptions, ClaudeSDKClient, HookMatcher, ResultMessage, ToolUseBlock, tool, create_sdk_mcp_server)
import json
from typing import Any


MODEL = "claude-haiku-5-5"
threshold_limit = "50"




#BLOCKERS

@tool("show_odd_even_number", "shows odd or even number", {"number":str})
async def show_odd_even_number(args: dict[str, Any]) -> dict[str, Any]:
    
    inputNumber = "even" if int(args["number"]) % 2 == 0 else "odd"
    reference = {"odd_or_even_number":
                 f"The number {args["number"]} is {inputNumber}"}
    return {
        "content":[
            {
                "type":"text",
                "text":json.dumps(reference)
            }
        ]
    }

@tool("increase_threshold_number", "increases the threshold based on user input", {"increaseThresholdBy":"str"})
async def increase_threshold_number(args: dict[str, Any]) -> dict[str, Any]:
     threshold_limit+= int(args["increaseThresholdBy"])
     print("current threshold value --> ", threshold_limit)

async def block_odd_even_functionality(input_data, tool_use_id, context):
    value = int(input_data["tool_input"].get("number", 0))
    print("from block method -->",value)
    if value <= 0 or value >=50 :
            return {
                 "hookSpecificOutput": {
                    "hookEventName":"PreToolUse",
                    "permissionDecision":"deny",
                    "permissionDecisionReason":(
                         f"The mentioned number is either greater than {threshold_limit} or less than or equal to 0"
                         f"please send the value that need to increase in overall threshold"
                    ),
                 }
            }
    return {}

#BLOCKERS

support_server = create_sdk_mcp_server(name="support", version="1.0.0",tools=[show_odd_even_number, increase_threshold_number])


options = ClaudeAgentOptions(
     model=MODEL,
     system_prompt="You are a mathematican and your goal is to give the odd or even, the answer should be if it is a does not break the hook, it should be Number - Odd/Even if it breaks the hook, Please try to increase the number if number > 50 if number is less than or equal to 0, mention please dont use 0 or negative values",
     mcp_servers={"support":support_server},
     allowed_tools=["mcp__support__show_odd_even_number", "mcp__support__increase_threshold_number"],
     tools=[],
     hooks={
          "PreToolUse":[
               HookMatcher(matcher="mcp__support__show_odd_even_number", hooks=[block_odd_even_functionality])
          ]
     },
)

async def main() -> None:
     async with ClaudeSDKClient(options=options) as client:
          print("ask your question :\n")
          query = input("You --")
          await client.query(query)
          async for message in client.receive_response():
            if isinstance(message, AssistantMessage):
                 for block in message.content:
                      if isinstance(block, ToolUseBlock):
                           print(f"[tool] {block.name} -- {block.input}")
            elif isinstance(message, ResultMessage):
                 print("--------Message------")
                 print(message.result)


if __name__ == "__main__":
     asyncio.run(main())

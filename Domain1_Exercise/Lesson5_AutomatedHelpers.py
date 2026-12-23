import asyncio
from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition, ResultMessage

MODEL = "claude-haiku-5-5"

options = ClaudeAgentOptions(
    model=MODEL,
    system_prompt=(
        "you are a coordinator. Goal: you goal is to collect the result from the helpers and give the count of numbers they collected"
        "Start independent helpers; you must never perform calculation"
        "make sure the values which helpers shared are within the threshold, if it breaches, inform why and who provided the correct result"
        "give the result like this for example: Odd numbers : [] (Count - *)"
    ),
    allowed_tools=["Task"],
    agents={
        "oddNumberAgent": AgentDefinition(
            description="you are a odd number agent and you need to collect the odd numbers ",
            prompt=("find out the odd numbers between mentioned threshold"),
            tools=[]
            ),
        "evenNumberAgent": AgentDefinition(
                    description="you are a even number agent and you need to collect the even numbers ",
                    prompt=("find out the even numbers between 21 to 30"),
                    tools=[]
                    ),
        "primeNumberAgent": AgentDefinition(
                    description="you are a prime number agent and you need to collect the prime numbers ",
                    prompt=("find out the prime numbers between mentioned threshold"),
                    tools=[]
                ),

    }
)

async def main() -> None:
    async for message in query(prompt="Find out the odd, even, prime numbers between 1 to 20", options=options):
        if isinstance(message, ResultMessage):
            print(message.result)


asyncio.run(main())



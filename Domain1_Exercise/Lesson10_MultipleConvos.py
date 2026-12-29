import asyncio
from claude_agent_sdk import ClaudeAgentOptions, query, ResultMessage


MODEL = "claude-haiku-5-5"

THRESHOLD = 20


async def run(prompt:str, options:ClaudeAgentOptions) -> tuple[str, str]:
    answer, sessionId = "",""
    async for message in query(options=options, prompt=prompt):
        if isinstance(message, ResultMessage):
            answer = message.result
            sessionId = message.session_id
    return answer, sessionId


async def main() -> None:
    options = {
        "model":MODEL,
        "tools":[],
        "max_turns":"3"
    }
    print("Ask your question")
    query = input("You --> ")
    _, initial_convo_id = await run(f"{query} upto {THRESHOLD}", ClaudeAgentOptions(**options))

    fork_convos = {"convo1":None, "convo2":None}
    sub_convo_1 =  ClaudeAgentOptions(**options, resume=initial_convo_id)
    sub_convo_2 =  ClaudeAgentOptions(**options, resume=initial_convo_id)
    base_convo =  ClaudeAgentOptions(**options, resume=initial_convo_id)
    while(True):
        print("To stop, type stop, or to have multiple convos, type convo1 or convo2, to go to main convo, type convo")
        inp = str(input("You -->"))
        print("type your question -->")
        question = input()
        if inp.lower() == "stop":
            break
        elif fork_convos[inp] is None:
            opt = ClaudeAgentOptions(**options, resume=initial_convo_id, fork_session=True)
        elif inp.lower() == "convo":
            opt =  ClaudeAgentOptions(**options, resume=initial_convo_id)
        else:
            opt = ClaudeAgentOptions(**options, resume=fork_convos[inp])

        answers, sessionId = await run(question, opt)
        print(answers)
 
        if inp !="convo":
            fork_convos[inp] = sessionId


if __name__ == "__main__":
    asyncio.run(main())
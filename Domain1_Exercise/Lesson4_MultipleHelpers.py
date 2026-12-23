import anthropic

client = anthropic.Anthropic()

MODEL = "claude-haiku-5-5"
SAFETY_CAP = 5


def run_helper(role:str, task: str) -> str:
    max_tokens = 300
    for i in range(1, SAFETY_CAP + 1):
        response = client.messages.create(
        max_tokens=max_tokens,  
        model=MODEL, 
        messages=[{"role":"user", "content":task}],
        system=role,
        )
        if response.stop_reason=="max_tokens":
            max_tokens+=200
            print("stop reason", response.stop_reason)
            continue
        return "".join(b.text for b in response.content if b.type=="text")
    return ""

topic = "Give me the number types between 1 to 15 along with the count"
subtopics = ["odd number", "even number", "prime number"]

combinedResult = {}
for subtopic in subtopics:
    combinedResult[subtopic] = run_helper(role = "you are a mathematician, give the type of number mentioned in the task",
                                          task = f"Task {topic}, and the number type is {subtopic}, you just list out like this for example : {subtopic} [values]"
                                          )


finalCombination = "\n\n".join(f"##{subtopic} \n{text}" for subtopic, text in combinedResult.items())



#print(finalCombination)
finalResult = run_helper(
    role = "you are a combinator and you need to use the results shared",
    task = f" use the result shared by helpers {finalCombination} and the outcome should like this for example: Odd numbers = [1,3,5] (Total - 3)",
)

print(finalResult)
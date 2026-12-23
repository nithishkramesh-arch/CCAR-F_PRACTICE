import anthropic

client = anthropic.Anthropic()

def askQuestions(question : str, maxToken : int ) -> None:
    response = client.messages.create(max_tokens=maxToken, model="claude-haiku-4-5", messages=[{"role":"user", "content":question,}])
    print("stop reason -- >", response.stop_reason)
    print("content --- >", response.content[0].text)

askQuestions("so far how much credits i have used", 40)
#askQuestions("give me a random number", 50)
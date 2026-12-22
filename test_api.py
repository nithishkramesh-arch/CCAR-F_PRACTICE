import anthropic

client=anthropic.Anthropic()
response = client.messages.create(model="claude-haiku-5-5", max_tokens=50, messages=[{"role":"user", "content":"who are you"}],)
print(response.content[0].text)
print("stop reason", response.stop_reason)

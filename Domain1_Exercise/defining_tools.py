import anthropic
import json

client = anthropic.Anthropic()
model = "claude-haiku-5-5"

tools = [
    {
        "name":"get_student_details",
        "description":"tool used to fetch student details",
        "input_schema":{
            "type":"object",
            "properties":{
            "studentId":{"type":"string", "description":"student id, example: Ram : 101"}
            },
        "required":["studentId"],
        },
    }
]

def get_student_details(studentId: str) -> dict :
    students = [{"studentId":"101", "Name":"Nithish", "Department":"CSE"}, {"studentId":"102", "Name":"Kumar", "Department":"ECE"}]
    for student in students:
        print(student["studentId"])
        if(student["studentId"] == studentId):
            return student
    return {}

message = [{"role":"user", "content": "give me the details about student 101"}]

response = client.messages.create(model=model, max_tokens=500, messages=message, tools=tools)

print("stop reason 1 --->", response.stop_reason)

if(response.stop_reason != "tool_use"):
    print("unexpected stop")
    raise SystemExit

responseFromClaude = next( b for b in response.content if b.type == "tool_use")
print("response from claude", responseFromClaude.name, responseFromClaude.input, "response id -->", responseFromClaude.id)

if(responseFromClaude.name == "get_student_details"):
    result = get_student_details(**responseFromClaude.input)
else:
    result = {"error":"differnt stuff"}

message.append({"role":"assistant", "content":response.content})
message.append({
    "role":"user",
    "content":[{
        "type":"tool_result",
        "tool_use_id":responseFromClaude.id,
        "content":json.dumps(result)
    }],
})

finalCall = client.messages.create(max_tokens=500, tools=tools, model=model, messages=  message)

print("result from final call -->", finalCall.content)


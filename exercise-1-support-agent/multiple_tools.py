import anthropic
import json

client = anthropic.Anthropic()

model = "claude-haiku-5-5"
SAFETY_CAP = 10

tools = [
    {
        "name":"get_student_details",
        "description": "to get the student details based on studentID, returns entire student details",
        "input_schema":{
            "type":"object",
            "properties":{
                "studentId":{"type":"string"}},
            "required":["studentId"]
        }
    },
    {
        "name":"get_department_details",
        "description": "to get the department details based on departmentId, return entire department details",
        "input_schema":{
            "type":"object",
            "properties":{
                "departmentId":{"type":"string"}
            },
            "required":["departmentId"]
        },
    }
]


def get_student_details(studentId: str) -> dict :
    students = [{"studentId":"101", "Name":"Nithish", "DepartmentId":"1"}, 
                {"studentId":"102", "Name":"Kumar", "Department":"2"},
                {"studentId":"103", "Name":"Karan", "Department":"2"},
                {"studentId":"104", "Name":"Kishore", "Department":"1"},
                {"studentId":"105", "Name":"Ram", "Department":"3"}]
    for student in students:
        print(student["studentId"])
        if(student["studentId"] == studentId):
            return student
    return {}

def get_department_details(departmentId: str) -> dict :
    departments = [
        {"departmentId":"1", "departmentName":"CSE"},
        {"departmentId":"2", "departmentName":"ECE"},
        {"departmentId":"3", "departmentName":"IT"}
    ]
    for department in departments:
        print(department["departmentId"])
        if(department["departmentId"] == departmentId):
            return department
    return {}

TOOL_FUNCTIONS = {"get_student_details": get_student_details, "get_department_details": get_department_details}

#
def callAgent(question: str) -> str:
    message = [{"role":"user", "content":question}]
    for turn in range(SAFETY_CAP + 1):
        response = client.messages.create(max_tokens=500, tools=tools, model=model, messages=message)
        message.append({"role":"assistant", "content":response.content})
        print("----------------------------")
        print("stop reason -- >", response.stop_reason)
        print("----------------------------")
        if(response.stop_reason == "end_turn"):
            return "".join(b.text for b in response.content if b.type == "text")

        if(response.stop_reason == "tool_use"):
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"running --> {block.type} {block.input}")
                    output = TOOL_FUNCTIONS[block.name](**block.input)
                    results.append(
                        {
                            "type":"tool_result",
                            "tool_use_id":block.id,
                            "content":json.dumps(output)
                        }
                    )
            message.append(
                {
                    "role":"user",
                    "content":results
                }
            )
            continue
        raise RuntimeError("stopped for unexpected reason")
    raise RuntimeError("safety cap reached")

question = input("enter your questions")
#finalResult = callAgent("give the student details for this id 101 along with department details, example: The ID 100 belongs to Student Name, and Student Name is from Department Name")
finalResult = callAgent(question)
print("***************")
print(finalResult)
print("***************")
            




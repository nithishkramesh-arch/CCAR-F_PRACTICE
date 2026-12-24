import anthropic
import json

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
SAFETY_CAP = 15
tools =[ 
    {
        "name":"get-student-details",
        "description":"used to fetch the student details",
        "input_schema":{
            "type":"object",
            "properties":{
                "studentId":{"type":"string", "description":"unique student id"
                             },
            
                },
                "required":["studentId"]
            }
    },
    {
        "name":"get-staff-details",
        "description":"used to fetch the staff details",
        "input_schema":{
            "type":"object",
            "properties":{
                "staffId":{"type":"string", "description":"unique staff id"},
            },
            "required":["staffId"]
        }
    },
    {
        "name":"get-department-details",
        "description":"used to fetch the department details",
        "input_schema":{
            "type":"object",
            "properties":{
                "departmentId":{"type":"string", "description":"unique departmentId id"},
                },
            "required":["departmentId"]
        }
    },
    {
        "name":"get-students-details-from-department",
        "description":"used to fetch the student details based on department",
        "input_schema":{
            "type":"object",
            "properties":{
                "departmentId":{"type":"string", "description":"unique departmentId id"},
            },
            "required":["departmentId"]
        } 
    },
    {
        "name":"remove-department",
        "description":"used to remove department along with students",
        "input_schema":{
            "type":"object",
            "properties":{
                "departmentId":{"type":"string", "description":"unique departmentId id"},
            },
            "required":["departmentId"]
        } 
    },
    {
        "name":"remove-student",
        "description":"used to remove students",
        "input_schema":{
            "type":"object",
            "properties":{
                "studentId":{"type":"string", "description":"unique studentId id"},
            },
            "required":["studentId"]
        } 
    },
    {
        "name":"add-student",
        "description":"used to add student",
        "input_schema":{
            "type":"object",
            "properties":{
                "studentName":{"type":"string", "description":"Name of the student"},
                "departmentId":{"type":"string", "description":"id of the department"},

            },
            "required":["studentName", "departmentId"]
        } 
    },
    {
        "name":"add-department",
        "description":"used to add department",
        "input_schema":{
            "type":"object",
            "properties":{
                "departmentName":{"type":"string", "description":"Name of the department"},
            },
            "required":["departmentName"]
        } 
    },
]

students = [
        {
            "studentId":"101",
            "studentName":"Nithish",
            "departmentId":"1"
        },
        {
            "studentId":"102",
            "studentName":"Kumar",
            "departmentId":"1"
        },
        {
            "studentId":"103",
            "studentName":"karan",
            "departmentId":"2"
        },
        {
            "studentId":"104",
            "studentName":"Rames",
            "departmentId":"3"
        },
        {
            "studentId":"105",
            "studentName":"Kiran",
            "departmentId":"3"
        }
    ]
departments = [
         {
              "departmentId":"1",
              "departmentName":"CSE"
         },
        {
              "departmentId":"2",
              "departmentName":"IT"
        },
        {
              "departmentId":"3",
              "departmentName":"MECH"
         }
    ]
def get_student_details(studentId : str) -> dict:
    for student in students:
        if student["studentId"] == studentId:
            return student
    return {"error":"student not found", "solution":"ask to share the available student id"}

def get_staff_details(staffId : str) -> dict:
    staffs = [
            {
                "staffId":"101",
                "studentName":"Nit",
            },
            {
                "staffId":"102",
                "studentName":"Kum",
            },
            {
                "staffId":"103",
                "studentName":"Kir",
            },
            {
                "staffId":"104",
                "studentName":"Luffy",
            },
        ]
    for staff in staffs:
            if staff["staffId"] == staffId:
                return staff
    return {"error":"staff not found", "solution":"ask to share the available staff id"}

def get_department_details(departmentId: str) -> dict:
    for department in departments:
        if department["departmentId"] == departmentId:
            return department
    return {"error":"department not found", "solution":"ask to share the available department id"}

def get_students_by_deparment(departmentId: str) -> list[dict]:
    students_by_department = []
    for student in students:
        if student["departmentId"] == departmentId:
            students_by_department.append(student)
    return {"error":"department is invalid or not found",
             "solution":"ask to share the available department id"}  if students_by_department.count == 0 else students_by_department

def remove_department(departmentId) -> list[dict]:
    removedDepartments = []
    removedStudents = []
    for department in departments:
        if department["departmentId"] == departmentId:
            removedDepartments.append(department)
            departments.remove(department)
    if removedDepartments.count == 0:
        return {"error":"department not found", "solution":"ask to share the available department id"}

    for student in students:
        if student["departmentId"] == departmentId:
            removedStudents.append(student)
            students.remove(student)

    return {"error":"students are not available in this department", 
            "solution":"ask to share the available department id"}



def remove_student(studentId: str) -> list[dict]:
    removedStudents = []
    for student in students:
        if student["studentId"] == studentId:
            students.remove(student)
            removedStudents.append(student)

    return {"error":"invalid student id", 
            "solution":"ask to share the available student id"} if removedStudents.count == 0 else removedStudents

def add_student(studentName:str, departmentId:str) -> list[dict]:
    studentId = str(100 + students.count+1)
    students.append({
        "studentId": studentId,
        "studentName":str(studentName),
        "departmentId":str(departmentId)
    })
    return students

TOOLS_LIST = {
    "get-student-details":get_student_details,
    "get-staff-details":get_staff_details,
    "get-department-details":get_department_details,
    "get-students-details-from-department":get_students_by_deparment,
    "remove-department":remove_department,
    "remove-student":remove_student,
    "add-student":add_student,
}

class SupportSession:
    PROTECTED = [ "get-student-details",
                 "get-department-details",
                 "get-students-details-from-department", 
                 "remove-department",
                 "remove-student",
                 "add-student"
                 ]
    def __init__(self):
        self.verifiedStaffId : str | None = None

    def run_tool(self, requiredAction:str, args:dict) -> tuple[dict, bool]:
        if requiredAction in self.PROTECTED and self.verifiedStaffId is None:
            return {
                "error":"user not authenticated",
                "solution":"As user to share the staff id, verify whether the staff is present and proceed further actions"
            }, True

        if requiredAction == "get-staff-details":
            staff = get_staff_details(**args)
            if "staffId" in staff:
                self.verifiedStaffId = staff["staffId"]
                print("Staff Authenticated")
                return staff, False
            return staff, True

        result = TOOLS_LIST[requiredAction](**args)
        return result, "error" in result




def handle_flow(session:SupportSession, user_text:str) -> str:
    messages = [
         {"role":"user", "content":user_text}
    ]
    for i in range(1, SAFETY_CAP+1):
        response = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
        print("stop reason -> ", response.stop_reason)
        if(response.stop_reason == "end_turn"):
            return "".join(content.text for content in response.content if content.type=="text")

        messages.append({
            "role":"assistant",
            "content":response.content
        })
        result =[]
        for block in response.content:
            #print(f"entire block ->", json.dumps(block))

            if block.type == "tool_use":
                print(f"block type -> {block.type} and block name -> {block.name} and block input -> {block.input}")
                output, isError = session.run_tool(block.name, block.input)
                result.append({
                    "type":"tool_result",
                    "tool_use_id":block.id,
                    "content":json.dumps(output),
                    "is_error":isError
                })

        messages.append({
            "role":"user",
            "content":result
        })
        continue

def main() -> None:
    session = SupportSession()  # new conversation = nobody verified

    print("Support chat. Type 'quit' to exit.")
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() in {"quit", "exit"}:
            break
        if not user_text:
            continue
        reply = handle_flow(session, user_text)
        print(f"Agent: {reply}")


if __name__ == "__main__":
    main()
                
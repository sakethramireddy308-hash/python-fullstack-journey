import json
student={
    "name":"saketh",
    "roll_no":25,
    "branch":"CSE AIML"
}
'''res=json.dumps(student)
print(res)

back=json.loads(res)
print(back)'''



with open("student.json","w")as file:
    json.dump(student,file,indent=4)

with open("student.json","r")as file:
    data=json.load(file)
    print(data)

print("student name:",data["name"])
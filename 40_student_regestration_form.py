import json

name=input("Enter your name:")
roll_no=int(input("Enter your roll number:"))
branch=input("Enter your branch:")
student={
    "Name":name,
    "Roll No":roll_no,
    "Branch":branch
}

with open("student.json","w")as file:
    json.dump(student,file,indent=4)

with open("student.json","r")as file:
    data=json.load(file)
    print(data)
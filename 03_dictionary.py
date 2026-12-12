student={"name":"Saketh","age":18,"branch":"CSE AIML","college":"SVCET"}

print("---Student Details---")
print("Name:",student["name"])
print("Age:",student["age"])
print("Branch:",student["branch"])
print("College:",student["college"])

student["city"]="Kadapa"

student["age"]=19
print("\n---Updated student details---")
print(student)

print("\nKeys:",student.keys())
print("Values:",student.values())
print(student.items())
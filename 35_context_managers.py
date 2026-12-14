with open("employee.txt","w") as file:
    file.write("\nName:Saketh Rami Reddy\n")
    file.write("ID:191115208\n")
    file.write("Salary:10000\n")

print("Employee Details Saved Successfully")

with open("employee.txt","r")as file:
    print(file.read())

with open("employee.txt","a") as file:
    file.write("Department:CSE AIML")

print("Employee Details Updated Successfully!")

with open("employee.txt","r")as file:
    print(file.read())

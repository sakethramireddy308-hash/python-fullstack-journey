with open("details.txt","w") as file:
    file.write("Name:Saketh\n")
    file.write("Age:18\n")

with open("details.txt","r") as file:
    data=file.read()

print(data)

with open("details.txt","a") as file:
    file.write("College:SVCET\n")

with open("details.txt","r") as file:
    print(file.read())


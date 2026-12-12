name=input("Enter name:")
marks=int(input("Enter marks:"))

print("\n----Student Details----")
print("Name:",name)
print("Marks:",marks)

if marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=50:
    print("Grade C")
elif marks>=35:
    print("Grade D")
else:
    print("Result:Fail")